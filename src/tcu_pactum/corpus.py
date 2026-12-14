"""Corpus limpo e chunks em JSONL, um registro por linha."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from pathlib import Path

from pydantic import BaseModel


def gravar_jsonl(itens: Iterable[BaseModel], caminho: Path | str) -> int:
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    total = 0
    with caminho.open("w", encoding="utf-8") as f:
        for item in itens:
            f.write(item.model_dump_json() + "\n")
            total += 1
    return total


def ler_jsonl[T: BaseModel](caminho: Path | str, tipo: type[T]) -> Iterator[T]:
    with Path(caminho).open(encoding="utf-8") as f:
        for linha in f:
            if linha.strip():
                yield tipo.model_validate_json(linha)
