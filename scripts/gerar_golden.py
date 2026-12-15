"""Gera os candidatos ao Golden Dataset com um LLM (Ollama ou API). Retoma de onde parou."""

from __future__ import annotations

import argparse
import time
from collections import Counter
from pathlib import Path

from tcu_pactum.config import ModeloConfig
from tcu_pactum.corpus import ler_jsonl
from tcu_pactum.env import carregar_dotenv
from tcu_pactum.generation.cliente import criar
from tcu_pactum.golden import gerar_item, selecionar
from tcu_pactum.ingest.csv_tcu import ler_jurisprudencia_selecionada
from tcu_pactum.schema import Acordao, ItemGolden

RAIZ = Path(__file__).parents[1]


def main() -> None:
    carregar_dotenv()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, default=RAIZ / "data/processed/acordaos.jsonl")
    parser.add_argument(
        "--enunciados", type=Path, default=RAIZ / "data/raw/jurisprudencia-selecionada.csv"
    )
    parser.add_argument("--saida", type=Path, default=RAIZ / "data/golden/candidatos_v0.jsonl")
    parser.add_argument(
        "--provedor",
        default="ollama",
        choices=["ollama", "openai", "maritaca", "anthropic"],
    )
    parser.add_argument("--modelo", default="qwen3:14b")
    parser.add_argument("--semente", type=int, default=42)
    args = parser.parse_args()

    regimes = {a.ref.chave: a.regime for a in ler_jsonl(args.corpus, Acordao)}
    tarefas = selecionar(ler_jurisprudencia_selecionada(args.enunciados), regimes,
                         semente=args.semente)
    print("tarefas:", dict(Counter(t.variante for t in tarefas)), flush=True)

    feitos: set[str] = set()
    if args.saida.exists():
        feitos = {item.id for item in ler_jsonl(args.saida, ItemGolden)}
    pendentes = [t for t in tarefas if t.id not in feitos]
    print(f"já gerados: {len(feitos)}; pendentes: {len(pendentes)}", flush=True)

    gerador = criar(
        ModeloConfig(
            provedor=args.provedor,
            modelo=args.modelo,
            num_ctx=8192 if args.provedor == "ollama" else None,
            temperatura=0.7,
            max_tokens=600,
        )
    )
    args.saida.parent.mkdir(parents=True, exist_ok=True)
    falhas = 0
    with args.saida.open("a", encoding="utf-8") as f:
        for i, tarefa in enumerate(pendentes, start=1):
            inicio = time.perf_counter()
            try:
                item = gerar_item(tarefa, lambda m: gerador.gerar(m, formato_json=True).texto)
            except RuntimeError as e:
                falhas += 1
                print(f"[{i}/{len(pendentes)}] falhou {e}", flush=True)
                continue
            f.write(item.model_dump_json() + "\n")
            f.flush()
            print(
                f"[{i}/{len(pendentes)}] {tarefa.id} ({time.perf_counter() - inicio:.0f} s): "
                f"{item.pergunta}",
                flush=True,
            )
    print(f"fim; falhas: {falhas}")


if __name__ == "__main__":
    main()
