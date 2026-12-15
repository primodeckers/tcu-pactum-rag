"""Piloto: juiz Claude Opus pré-filtra uma amostra estratificada do Golden.

Uso (na raiz):
  .venv/Scripts/python.exe scripts/piloto_juiz_golden.py

Lê data/golden/candidatos_v0.jsonl, julga N pares e grava
data/golden/piloto_juiz_opus.jsonl (+ resumo no stdout).
Não imprime a chave Anthropic.
"""

from __future__ import annotations

import json
import re
import time
from collections import Counter, defaultdict
from pathlib import Path

from tcu_pactum.config import ModeloConfig
from tcu_pactum.env import carregar_dotenv
from tcu_pactum.generation.cliente import criar

RAIZ = Path(__file__).resolve().parents[1]
ENTRADA = RAIZ / "data" / "golden" / "candidatos_v0.jsonl"
SAIDA = RAIZ / "data" / "golden" / "piloto_juiz_opus.jsonl"

METAS = {
    "busca_direta": 7,
    "multi_hop": 5,
    "evolucao": 4,
    "fora_de_escopo": 4,
}

SISTEMA = """Você é revisor do Golden Dataset de jurisprudência do TCU (licitações/contratos).
Avalie se o par pergunta/resposta_referencia é adequado como gabarito de benchmark RAG.

Critérios:
- pergunta clara e realista em português
- resposta fiel aos acórdãos de suporte indicados (sem inventar tese)
- tipo coerente (busca_direta, multi_hop, evolucao, fora_de_escopo)
- fora_de_escopo deve ter resposta de abstenção ou indicar ausência de respaldo

Responda SOMENTE com JSON válido, sem markdown:
{"veredicto":"aceita"|"rejeita"|"duvida","nota":0-10,"motivo":"frase curta"}
"""


def amostra_estratificada(itens: list[dict], metas: dict[str, int]) -> list[dict]:
    por: dict[str, list[dict]] = defaultdict(list)
    for i in itens:
        por[str(i.get("tipo"))].append(i)
    saida: list[dict] = []
    for tipo, n in metas.items():
        saida.extend(por.get(tipo, [])[:n])
    return saida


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


def montar_user(item: dict) -> str:
    acordaos = item.get("acordaos_suporte") or []
    return (
        f"id: {item.get('id')}\n"
        f"tipo: {item.get('tipo')}\n"
        f"pergunta: {item.get('pergunta')}\n"
        f"resposta_referencia: {item.get('resposta_referencia')}\n"
        f"acordaos_suporte: {json.dumps(acordaos, ensure_ascii=False)}\n"
        f"enunciado_origem: {item.get('enunciado_origem') or ''}\n"
    )


def main() -> None:
    carregar_dotenv()
    itens = [json.loads(l) for l in ENTRADA.read_text(encoding="utf-8").splitlines() if l.strip()]
    amostra = amostra_estratificada(itens, METAS)
    print(f"amostra={len(amostra)} tipos={dict(Counter(i['tipo'] for i in amostra))}")

    # smoke curto
    juiz = criar(
        ModeloConfig.model_validate(
            {"provedor": "anthropic", "modelo": "claude-opus-4-5", "max_tokens": 256}
        )
    )
    t0 = time.perf_counter()
    smoke = juiz.gerar(
        [
            {"role": "system", "content": "Responda só com a palavra ok."},
            {"role": "user", "content": "ping"},
        ]
    )
    print(
        f"smoke_ok modelo={juiz.modelo} lat={smoke.latencia_s:.2f}s "
        f"texto={smoke.texto!r} tok={smoke.tokens_entrada}/{smoke.tokens_saida}"
    )

    resultados: list[dict] = []
    contagem: Counter[str] = Counter()
    tok_in = tok_out = 0
    for i, item in enumerate(amostra, 1):
        t = time.perf_counter()
        try:
            gerada = juiz.gerar(
                [
                    {"role": "system", "content": SISTEMA},
                    {"role": "user", "content": montar_user(item)},
                ]
            )
            julgamento = extrair_json(gerada.texto)
            veredicto = str(julgamento.get("veredicto", "duvida")).lower().strip()
            if veredicto not in {"aceita", "rejeita", "duvida"}:
                veredicto = "duvida"
            tok_in += gerada.tokens_entrada
            tok_out += gerada.tokens_saida
            registro = {
                **item,
                "juiz": {
                    "modelo": juiz.modelo,
                    "veredicto": veredicto,
                    "nota": julgamento.get("nota"),
                    "motivo": julgamento.get("motivo", ""),
                    "tokens_entrada": gerada.tokens_entrada,
                    "tokens_saida": gerada.tokens_saida,
                    "latencia_s": round(gerada.latencia_s, 3),
                },
            }
        except Exception as e:
            veredicto = "erro"
            registro = {
                **item,
                "juiz": {"modelo": juiz.modelo, "veredicto": "erro", "motivo": str(e)[:300]},
            }
        contagem[veredicto] += 1
        resultados.append(registro)
        print(
            f"[{i}/{len(amostra)}] {item['id']} -> {veredicto} "
            f"({time.perf_counter() - t:.1f}s)"
        )

    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with SAIDA.open("w", encoding="utf-8") as f:
        for r in resultados:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # custo aproximado Opus 4.5: $5/M in, $25/M out
    custo = tok_in / 1_000_000 * 5 + tok_out / 1_000_000 * 25
    print("---")
    print(f"arquivo={SAIDA}")
    print(f"contagem={dict(contagem)}")
    print(f"tokens_in={tok_in} tokens_out={tok_out} custo_usd~={custo:.4f}")
    print(f"wall_total_s={time.perf_counter() - t0:.1f}")
    print("PILOTO_OK")


if __name__ == "__main__":
    main()
