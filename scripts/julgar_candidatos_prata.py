"""Juiz Opus nos candidatos que ainda não passaram por humano (nível prata).

Julga cada candidato com o mesmo critério e os mesmos dados do piloto
(pergunta, resposta, acórdãos de suporte, enunciado de origem). O veredicto NÃO
depende da busca: exigir que o suporte apareça nos 30 chunks aceitaria só o que a
busca já acha e inflaria o Recall@K do Golden. A busca de produção roda à parte,
só para gravar `suporte_nos_30` (posição de cada acórdão de suporte, ou "fora").

Fora da fila ficam os 10 assinados (golden_piloto_v0) e os 4 que o humano
rejeitou. Retoma sozinho se o arquivo de saída já existir.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/julgar_candidatos_prata.py [--limite N] [--teto-usd 5]
Grava data/golden/prata_juiz_opus.jsonl.
"""

from __future__ import annotations

import argparse
import json
import re
import time
from collections import Counter
from pathlib import Path

from tcu_pactum.config import ModeloConfig, carregar
from tcu_pactum.env import carregar_dotenv
from tcu_pactum.evaluation.recuperacao import acordaos_ranqueados
from tcu_pactum.generation.cliente import criar
from tcu_pactum.pipeline import carregar_buscador, filtros_da_consulta
from tcu_pactum.schema import RefAcordao

RAIZ = Path(__file__).resolve().parents[1]
GOLDEN = RAIZ / "data" / "golden"
CANDIDATOS = GOLDEN / "candidatos_v0.jsonl"
OURO = GOLDEN / "golden_piloto_v0.jsonl"
HUMANA = GOLDEN / "piloto_revisao_humana.jsonl"
SAIDA = GOLDEN / "prata_juiz_opus.jsonl"
PRECO_ENTRADA = 5.0
PRECO_SAIDA = 25.0

SISTEMA = """Você é revisor do Golden Dataset de jurisprudência do TCU (licitações/contratos).
Avalie se o par pergunta/resposta_referencia é adequado como gabarito de benchmark RAG.
O par foi gerado por um LLM a partir do enunciado de origem, sem revisão humana.
Este veredicto será o único filtro antes de o par entrar no benchmark: na dúvida, use "duvida".

Critérios:
- pergunta clara e realista em português
- resposta fiel aos acórdãos de suporte e ao enunciado de origem (sem inventar tese, sem extrapolar)
- os acórdãos de suporte indicados são os que sustentam a resposta
- tipo coerente (busca_direta, multi_hop, evolucao, fora_de_escopo)
- fora_de_escopo deve ter resposta de abstenção ou indicar ausência de respaldo

O corpus cobre 2021 a 2026. Acórdão de 2026 não é data futura.

Responda SOMENTE com JSON válido, sem markdown:
{"veredicto":"aceita"|"rejeita"|"duvida","nota":0-10,"motivo":"frase curta"}
"""


def ler_jsonl(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    return [json.loads(x) for x in caminho.read_text(encoding="utf-8").splitlines() if x.strip()]


def extrair_json(texto: str) -> dict:
    texto = texto.strip()
    if texto.startswith("```"):
        texto = re.sub(r"^```(?:json)?\s*", "", texto)
        texto = re.sub(r"\s*```$", "", texto)
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        achado = re.search(r"\{.*\}", texto, re.DOTALL)
        if not achado:
            raise
        return json.loads(achado.group(0))


def montar_user(item: dict) -> str:
    return (
        f"id: {item['id']}\n"
        f"tipo: {item['tipo']}\n"
        f"pergunta: {item['pergunta']}\n"
        f"resposta_referencia: {item['resposta_referencia']}\n"
        f"acordaos_suporte: {json.dumps(item.get('acordaos_suporte') or [], ensure_ascii=False)}\n"
        f"enunciado_origem: {item.get('enunciado_origem') or ''}\n"
    )


def posicoes_do_suporte(item: dict, buscador, cfg) -> dict:
    filtros = filtros_da_consulta(cfg.recuperacao, item["pergunta"])
    candidatos = buscador.buscar(item["pergunta"], cfg.recuperacao.k, filtros)
    ranking = [r.chave for r in acordaos_ranqueados(candidatos)]
    suporte = [RefAcordao.model_validate(r).chave for r in item.get("acordaos_suporte") or []]
    pos = {c: (ranking.index(c) + 1 if c in ranking else None) for c in suporte}
    return {
        "k": cfg.recuperacao.k,
        "posicao": {c: (p if p is not None else "fora") for c, p in pos.items()},
        "todos_nos_30": bool(suporte) and all(p is not None for p in pos.values()),
        "algum_nos_30": any(p is not None for p in pos.values()),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limite", type=int, default=None, help="só os N primeiros (teste)")
    parser.add_argument("--teto-usd", type=float, default=5.0)
    args = parser.parse_args()

    carregar_dotenv()
    cfg = carregar(RAIZ / "configs" / "exemplo_estagio1.yaml")
    fora = {r["id"] for r in ler_jsonl(OURO)}
    fora |= {r["id"] for r in ler_jsonl(HUMANA) if str(r.get("decisao")).lower() == "rejeitar"}
    fila = [c for c in ler_jsonl(CANDIDATOS) if c["id"] not in fora]
    feitos = {r["id"] for r in ler_jsonl(SAIDA) if r.get("juiz", {}).get("veredicto") != "erro"}
    pendentes = [c for c in fila if c["id"] not in feitos]
    if args.limite:
        pendentes = pendentes[: args.limite]
    gasto = sum(float(r.get("juiz", {}).get("custo_usd") or 0) for r in ler_jsonl(SAIDA))
    print(
        f"candidatos={len(ler_jsonl(CANDIDATOS))} fora_da_fila={len(fora)} fila={len(fila)} "
        f"ja_julgados={len(feitos)} pendentes={len(pendentes)} gasto_usd={gasto:.4f}",
        flush=True,
    )
    if not pendentes:
        return

    buscador = carregar_buscador(cfg, RAIZ)
    juiz = criar(
        ModeloConfig.model_validate(
            {"provedor": "anthropic", "modelo": "claude-opus-4-5", "max_tokens": 256}
        )
    )
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    contagem: Counter[str] = Counter()
    try:
        with SAIDA.open("a", encoding="utf-8") as saida:
            for i, item in enumerate(pendentes, start=1):
                if gasto >= args.teto_usd:
                    print(f"parei no teto gasto_usd={gasto:.4f}", flush=True)
                    break
                t = time.perf_counter()
                try:
                    busca = posicoes_do_suporte(item, buscador, cfg)
                    gerada = juiz.gerar(
                        [
                            {"role": "system", "content": SISTEMA},
                            {"role": "user", "content": montar_user(item)},
                        ]
                    )
                    corpo = extrair_json(gerada.texto)
                    veredicto = str(corpo.get("veredicto", "duvida")).lower().strip()
                    if veredicto not in {"aceita", "rejeita", "duvida"}:
                        veredicto = "duvida"
                    custo = (
                        gerada.tokens_entrada / 1e6 * PRECO_ENTRADA
                        + gerada.tokens_saida / 1e6 * PRECO_SAIDA
                    )
                    gasto += custo
                    registro = {
                        **item,
                        "suporte_nos_30": busca,
                        "juiz": {
                            "modelo": juiz.modelo,
                            "veredicto": veredicto,
                            "nota": corpo.get("nota"),
                            "motivo": str(corpo.get("motivo", ""))[:300],
                            "tokens_entrada": gerada.tokens_entrada,
                            "tokens_saida": gerada.tokens_saida,
                            "latencia_s": round(gerada.latencia_s, 3),
                            "custo_usd": round(custo, 6),
                        },
                    }
                except Exception as erro:
                    veredicto = "erro"
                    registro = {
                        **item,
                        "juiz": {
                            "modelo": juiz.modelo,
                            "veredicto": "erro",
                            "motivo": str(erro)[:300],
                        },
                    }
                contagem[veredicto] += 1
                saida.write(json.dumps(registro, ensure_ascii=False) + "\n")
                saida.flush()
                print(
                    f"[{i}/{len(pendentes)}] {item['id']} {veredicto} "
                    f"gasto_usd={gasto:.4f} ({time.perf_counter() - t:.1f}s)",
                    flush=True,
                )
    finally:
        cliente = getattr(buscador.base.buscadores[1], "cliente", None)
        if cliente is not None:
            cliente.close()
    print(f"contagem={dict(contagem)} gasto_usd={gasto:.4f} arquivo={SAIDA}", flush=True)


if __name__ == "__main__":
    main()
