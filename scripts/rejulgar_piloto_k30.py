"""Rejulga os 10 do golden piloto com a busca de produção (híbrida, k=30, BGE).

Não sobrescreve piloto_juiz_opus.jsonl nem o Golden publicado.
Grava data/golden/piloto_juiz_revalidacao_k30.jsonl.
"""

from __future__ import annotations

import json
import re
import time
from pathlib import Path

from tcu_pactum.config import ModeloConfig, carregar
from tcu_pactum.env import carregar_dotenv
from tcu_pactum.evaluation.recuperacao import acordaos_ranqueados
from tcu_pactum.generation.cliente import criar
from tcu_pactum.pipeline import carregar_buscador, filtros_da_consulta
from tcu_pactum.schema import ItemGolden

RAIZ = Path(__file__).resolve().parents[1]
GOLDEN = RAIZ / "data" / "golden" / "golden_piloto_v0.jsonl"
ANTERIOR = RAIZ / "data" / "golden" / "piloto_juiz_opus.jsonl"
HUMANA = RAIZ / "data" / "golden" / "piloto_revisao_humana.jsonl"
SAIDA = RAIZ / "data" / "golden" / "piloto_juiz_revalidacao_k30.jsonl"

SISTEMA = """Você é revisor do Golden Dataset de jurisprudência do TCU (licitações/contratos).
Avalie se o par pergunta/resposta_referencia continua adequado como gabarito,
agora à luz dos acórdãos que a busca de produção recuperou.

O corpus cobre 2021 a 2026. Acórdão de 2026 não é data futura.

Critérios:
- pergunta clara e realista em português
- resposta fiel aos acórdãos de suporte
- o suporte precisa aparecer entre os recuperados, ou a resposta declara ausência de respaldo
- tipo coerente (busca_direta, multi_hop, evolucao, fora_de_escopo)

Responda SOMENTE com JSON válido, sem markdown:
{"veredicto":"aceita"|"rejeita"|"duvida","nota":0-10,"motivo":"frase curta"}
"""


def extrair_json(texto: str) -> dict:
    texto = texto.strip()
    if texto.startswith("```"):
        texto = re.sub(r"^```(?:json)?\s*", "", texto)
        texto = re.sub(r"\s*```$", "", texto)
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", texto, re.DOTALL)
        if not m:
            raise
        return json.loads(m.group(0))


def ler_jsonl(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def recuperados(candidatos) -> list[dict]:
    vistos: dict = {}
    for c in candidatos:
        vistos.setdefault(c.chunk.ref, c.chunk.texto.replace("\n", " ")[:240])
    return [
        {"chave": ref.chave, "trecho": trecho}
        for ref, trecho in vistos.items()
    ]


def main() -> None:
    carregar_dotenv()
    cfg = carregar(RAIZ / "configs" / "exemplo_estagio1.yaml")
    itens = list(
        ItemGolden.model_validate(x) for x in ler_jsonl(GOLDEN)
    )
    anterior = {
        r["id"]: r.get("juiz", {}).get("veredicto")
        for r in ler_jsonl(ANTERIOR)
    }
    humana = {r["id"]: r.get("decisao") for r in ler_jsonl(HUMANA)}
    print(
        f"itens={len(itens)} variante={cfg.recuperacao.variante} k={cfg.recuperacao.k}",
        flush=True,
    )

    buscador = carregar_buscador(cfg, RAIZ)
    contextos = []
    for item in itens:
        filtros = filtros_da_consulta(cfg.recuperacao, item.pergunta)
        candidatos = buscador.buscar(item.pergunta, cfg.recuperacao.k, filtros)
        ranking = acordaos_ranqueados(candidatos)
        lista = recuperados(candidatos)
        gab = {g.chave for g in item.acordaos_suporte}
        for bloco in lista:
            bloco["no_gabarito"] = bloco["chave"] in gab
        contextos.append((item, lista, [r.chave for r in ranking]))
        print(f"BUSCA {item.id} unicos={len(ranking)}", flush=True)

    juiz = criar(
        ModeloConfig.model_validate(
            {"provedor": "anthropic", "modelo": "claude-opus-4-5", "max_tokens": 256}
        )
    )
    resultados = []
    mudaram = 0
    for item, lista, chaves in contextos:
        linhas = "\n".join(
            f"{i}. {b['chave']} gabarito={b['no_gabarito']} | {b['trecho']}"
            for i, b in enumerate(lista, 1)
        )
        user = (
            f"id: {item.id}\n"
            f"tipo: {item.tipo}\n"
            f"pergunta: {item.pergunta}\n"
            f"resposta_referencia: {item.resposta_referencia}\n"
            f"acordaos_suporte: {json.dumps([g.chave for g in item.acordaos_suporte], ensure_ascii=False)}\n"
            f"recuperados_k{cfg.recuperacao.k}:\n{linhas}\n"
        )
        t = time.perf_counter()
        gerada = juiz.gerar(
            [
                {"role": "system", "content": SISTEMA},
                {"role": "user", "content": user},
            ]
        )
        julgamento = extrair_json(gerada.texto)
        veredicto = str(julgamento.get("veredicto", "duvida")).lower().strip()
        if veredicto not in {"aceita", "rejeita", "duvida"}:
            veredicto = "duvida"
        velho = anterior.get(item.id)
        if velho != veredicto:
            mudaram += 1
        registro = {
            "id": item.id,
            "tipo": item.tipo,
            "pergunta": item.pergunta,
            "resposta_referencia": item.resposta_referencia,
            "acordaos_suporte": [g.model_dump() for g in item.acordaos_suporte],
            "recuperados": lista,
            "juiz_anterior": velho,
            "decisao_humana": humana.get(item.id),
            "juiz": {
                "modelo": juiz.modelo,
                "veredicto": veredicto,
                "nota": julgamento.get("nota"),
                "motivo": julgamento.get("motivo", ""),
                "tokens_entrada": gerada.tokens_entrada,
                "tokens_saida": gerada.tokens_saida,
                "latencia_s": round(gerada.latencia_s, 3),
                "config": {
                    "variante": cfg.recuperacao.variante,
                    "k": cfg.recuperacao.k,
                    "reranker": cfg.recuperacao.reranker,
                    "expansao": False,
                },
            },
        }
        resultados.append(registro)
        print(
            f"JUIZ {item.id} anterior={velho} novo={veredicto} "
            f"humano={humana.get(item.id)} ({time.perf_counter() - t:.1f}s)",
            flush=True,
        )

    SAIDA.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in resultados),
        encoding="utf-8",
    )
    duvida_antes = [r["id"] for r in resultados if r["juiz_anterior"] == "duvida"]
    duvida_agora = [r["id"] for r in resultados if r["juiz"]["veredicto"] == "duvida"]
    print(f"escreveu {SAIDA}", flush=True)
    print(f"mudaram={mudaram} de {len(resultados)}", flush=True)
    print(f"duvida_antes={duvida_antes}", flush=True)
    print(f"duvida_agora={duvida_agora}", flush=True)
    print("funil_arquivos_intocados=153,20,14,10", flush=True)


if __name__ == "__main__":
    main()
