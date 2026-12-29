"""RAGAS (fidelidade e correção factual) nas respostas dos 51 pares ouro, com o GPT 5.2 como juiz.

Os 30 chunks de contextos_golden_v0_ouro_k30.jsonl e a resposta de referência do golden_v0.
O juiz do RAGAS é o GPT 5.2 (não o Opus das rodadas antigas): a série não se compara
direto com ragas_geradores_piloto_k30.jsonl e ragas_candidatos_v0.jsonl.
Retoma de onde parou e para no teto de custo.

Uso: .venv/Scripts/python.exe scripts/avaliar_ragas_golden.py --limite 3 --teto-usd 20
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from pathlib import Path

from tcu_pactum.env import carregar_dotenv
from tcu_pactum.evaluation import ragas_pt
from tcu_pactum.evaluation.abstencao import eh_abstencao
from tcu_pactum.schema import Candidato

RAIZ = Path(__file__).resolve().parents[1]
PASTA = RAIZ / "data" / "avaliacao"
RESPOSTAS = PASTA / "geradores_golden_v0_ouro_k30.jsonl"
CONTEXTOS = PASTA / "contextos_golden_v0_ouro_k30.jsonl"
GOLDEN = RAIZ / "data" / "golden" / "golden_v0.jsonl"
PROMPTS = RAIZ / "configs" / "prompts_ragas_pt"
SAIDA = PASTA / "ragas_geradores_golden_v0_ouro_k30.jsonl"
JUIZ = "gpt-5.2"
PRECO_ENTRADA = 1.75
PRECO_SAIDA = 14.0
CONTA = {"entrada": 0, "saida": 0}


def ler(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def embrulhar(cliente):
    original = cliente.chat.completions.create

    async def create(*args, **kwargs):
        resposta = await original(*args, **kwargs)
        uso = getattr(resposta, "usage", None)
        if uso is not None:
            CONTA["entrada"] += int(getattr(uso, "prompt_tokens", 0) or 0)
            CONTA["saida"] += int(getattr(uso, "completion_tokens", 0) or 0)
        return resposta

    cliente.chat.completions.create = create
    return cliente


def custo() -> float:
    return CONTA["entrada"] / 1e6 * PRECO_ENTRADA + CONTA["saida"] / 1e6 * PRECO_SAIDA


async def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--limite", type=int, default=None)
    ap.add_argument("--teto-usd", type=float, default=20.0)
    ap.add_argument("--fatia", default="0/1", help="K/N: processa só as respostas de índice mod N == K")
    args = ap.parse_args()
    fatia, total = (int(x) for x in args.fatia.split("/"))

    carregar_dotenv()
    from openai import AsyncOpenAI
    from ragas.llms import llm_factory

    juiz = llm_factory(JUIZ, provider="openai", client=embrulhar(AsyncOpenAI()), max_tokens=8192)
    metricas = ragas_pt.criar_metricas(juiz, PROMPTS)
    por_ctx = {c["id"]: c for c in ler(CONTEXTOS)}
    por_ref = {g["id"]: g["resposta_referencia"] for g in ler(GOLDEN)}
    respostas = [r for r in ler(RESPOSTAS) if not r.get("erro")]
    feitos = {(r["id"], r["gerador"]) for r in ler(SAIDA) if not r.get("erro")}
    gasto_antes = sum(float(r.get("custo_usd") or 0) for r in ler(SAIDA))
    print(f"respostas={len(respostas)} ja={len(feitos)} gasto_anterior={gasto_antes:.2f}", flush=True)
    feitas = 0
    with SAIDA.open("a", encoding="utf-8") as saida:
        for i, item in enumerate(respostas, start=1):
            if (item["id"], item["modelo"]) in feitos or i % total != fatia:
                continue
            if gasto_antes + custo() * total >= args.teto_usd:
                print("parei no teto", flush=True)
                break
            if args.limite is not None and feitas >= args.limite:
                print(f"parei no limite de {args.limite}", flush=True)
                break
            ctx = por_ctx[item["id"]]
            vistos = [Candidato.model_validate(c).chunk.texto_indexavel() for c in ctx["candidatos"]]
            base = {"id": item["id"], "tipo": item["tipo"], "gerador": item["modelo"], "juiz": JUIZ}
            antes = custo()
            try:
                if eh_abstencao(item["texto"]):
                    notas = {"faithfulness": None, "factual_correctness": None}
                    registro = {**base, "abstencao": True, **notas}
                else:
                    notas = await ragas_pt.avaliar(
                        metricas, ctx["pergunta"], item["texto"], vistos, por_ref.get(item["id"]) or ""
                    )
                    registro = {**base, "abstencao": False, **notas}
            except Exception as erro:
                registro = {**base, "abstencao": False, "faithfulness": None,
                            "factual_correctness": None, "erro": str(erro)[:300]}
            registro["custo_usd"] = round(custo() - antes, 5)
            feitas += 1
            saida.write(json.dumps(registro, ensure_ascii=False) + "\n")
            saida.flush()
            print(f"[{i}/{len(respostas)}] {item['id']} {item['modelo']} "
                  f"fid={registro.get('faithfulness')} corr={registro.get('factual_correctness')} "
                  f"{registro.get('erro', '')} total_usd={gasto_antes + custo():.3f}", flush=True)
    print(f"arquivo={SAIDA} custo_usd={custo():.3f} tok_in={CONTA['entrada']} tok_out={CONTA['saida']}", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
