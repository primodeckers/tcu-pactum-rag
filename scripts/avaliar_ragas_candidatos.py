"""Fidelidade e correção factual dos 153 candidatos, via ragas_pt.

O jsonl não grava qual modelo escreveu os pares. O padrão de
scripts/gerar_golden.py é qwen3:14b. Sabiá e GPT não têm arquivo de candidatos.

O contexto e a referência são os enunciados que o gerador recebeu.
Abstenção não recebe nota, como em ragas_pt.avaliar.
"""

from __future__ import annotations

import asyncio
import json
from pathlib import Path

from tcu_pactum.corpus import ler_jsonl
from tcu_pactum.env import carregar_dotenv
from tcu_pactum.evaluation import ragas_pt
from tcu_pactum.evaluation.abstencao import eh_abstencao
from tcu_pactum.ingest.csv_tcu import ler_jurisprudencia_selecionada
from tcu_pactum.schema import Enunciado, ItemGolden

RAIZ = Path(__file__).parents[1]
CANDIDATOS = RAIZ / "data/golden/candidatos_v0.jsonl"
ENUNCIADOS = RAIZ / "data/raw/jurisprudencia-selecionada.csv"
PROMPTS = RAIZ / "configs/prompts_ragas_pt"
SAIDA = RAIZ / "data/avaliacao/ragas_candidatos_v0.jsonl"
GERADOR = "qwen3:14b"
JUIZ = "claude-opus-4-5"


def contextos(item: ItemGolden, por_chave: dict[str, Enunciado]) -> list[str]:
    chaves = [p.strip() for p in (item.enunciado_origem or "").split(",") if p.strip()]
    textos = []
    for chave in chaves:
        enunciado = por_chave.get(chave)
        if enunciado is None:
            continue
        textos.append(f"Acórdão {enunciado.ref.chave}:\n{enunciado.enunciado}")
    return textos


def ja_feitos() -> set[str]:
    if not SAIDA.exists():
        return set()
    feitos = set()
    for linha in SAIDA.read_text(encoding="utf-8").splitlines():
        if linha.strip():
            feitos.add(json.loads(linha)["id"])
    return feitos


async def preparar(juiz):
    pronto = (PROMPTS / "faithfulness.statement_generator_prompt.json").exists()
    if pronto:
        return ragas_pt.criar_metricas(juiz, PROMPTS)
    from ragas.metrics.collections import FactualCorrectness, Faithfulness

    fidelidade = Faithfulness(llm=juiz)
    correcao = FactualCorrectness(llm=juiz, mode="f1")
    print("traduzindo prompts do RAGAS", flush=True)
    await ragas_pt.adaptar(fidelidade, "faithfulness", juiz, PROMPTS)
    await ragas_pt.adaptar(correcao, "factual_correctness", juiz, PROMPTS)
    return ragas_pt.criar_metricas(juiz, PROMPTS)


async def main() -> None:
    carregar_dotenv()
    from anthropic import Anthropic
    from ragas.llms import llm_factory

    # O SDK novo da Anthropic não aceita temperature em Messages.create.
    juiz = llm_factory(JUIZ, provider="anthropic", client=Anthropic(), max_tokens=4096)
    metricas = await preparar(juiz)
    por_chave = {e.key: e for e in ler_jurisprudencia_selecionada(ENUNCIADOS)}
    itens = list(ler_jsonl(CANDIDATOS, ItemGolden))
    feitos = ja_feitos()
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    print(f"candidatos={len(itens)} já={len(feitos)} gerador={GERADOR}", flush=True)

    with SAIDA.open("a", encoding="utf-8") as saida:
        for i, item in enumerate(itens, start=1):
            if item.id in feitos:
                continue
            blocos = contextos(item, por_chave)
            if eh_abstencao(item.resposta_referencia):
                notas = {"faithfulness": None, "factual_correctness": None}
                abstencao = True
            elif not blocos:
                print(f"[{i}/{len(itens)}] {item.id} sem enunciado", flush=True)
                continue
            else:
                abstencao = False
                try:
                    notas = await ragas_pt.avaliar(
                        metricas,
                        item.pergunta,
                        item.resposta_referencia,
                        blocos,
                        "\n\n".join(blocos),
                    )
                except Exception as erro:
                    print(f"[{i}/{len(itens)}] {item.id} erro {erro}", flush=True)
                    saida.write(
                        json.dumps(
                            {
                                "id": item.id,
                                "gerador": GERADOR,
                                "juiz": JUIZ,
                                "abstencao": False,
                                "faithfulness": None,
                                "factual_correctness": None,
                                "erro": str(erro)[:300],
                            },
                            ensure_ascii=False,
                        )
                        + "\n"
                    )
                    saida.flush()
                    continue
            registro = {
                "id": item.id,
                "gerador": GERADOR,
                "juiz": JUIZ,
                "abstencao": abstencao,
                **notas,
            }
            saida.write(json.dumps(registro, ensure_ascii=False) + "\n")
            saida.flush()
            print(
                f"[{i}/{len(itens)}] {item.id} "
                f"fid={notas['faithfulness']} corr={notas['factual_correctness']}",
                flush=True,
            )


if __name__ == "__main__":
    asyncio.run(main())
