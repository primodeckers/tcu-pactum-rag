"""Lê os CSVs de data/raw, aplica o recorte e grava o corpus limpo em JSONL."""

from __future__ import annotations

import argparse
from collections.abc import Iterator
from pathlib import Path

from tcu_pactum.corpus import gravar_jsonl
from tcu_pactum.ingest.csv_tcu import ler_acordaos
from tcu_pactum.ingest.recorte import no_recorte
from tcu_pactum.schema import Acordao

RAIZ = Path(__file__).parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--anos", nargs="+", type=int, default=list(range(2021, 2027)))
    parser.add_argument("--entrada", type=Path, default=RAIZ / "data" / "raw")
    parser.add_argument(
        "--saida", type=Path, default=RAIZ / "data" / "processed" / "acordaos.jsonl"
    )
    args = parser.parse_args()

    por_ano: dict[int, int] = {}

    def recorte() -> Iterator[Acordao]:
        for ano in args.anos:
            por_ano[ano] = 0
            for acordao in ler_acordaos(args.entrada / f"acordao-completo-{ano}.csv"):
                if no_recorte(acordao):
                    por_ano[ano] += 1
                    yield acordao
            print(f"{ano}: {por_ano[ano]} acórdãos", flush=True)

    total = gravar_jsonl(recorte(), args.saida)
    print(f"total: {total} acórdãos em {args.saida}")


if __name__ == "__main__":
    main()
