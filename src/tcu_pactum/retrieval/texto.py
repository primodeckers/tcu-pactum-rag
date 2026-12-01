"""Tokenização para o BM25."""

from __future__ import annotations

import re
import unicodedata

STOPWORDS = frozenset(
    """
    a ao aos as ate com como da das de dela dele deles do dos e ela elas ele eles em entre
    era essa esse esta este eu foi for ha isso isto ja la lhe mais mas me mesmo meu minha
    muito na nas nao nem no nos o os ou para pela pelas pelo pelos por qual quando que quem
    se sem ser seu seus sua suas so tambem te tem ter um uma umas uns voce sao sobre sob
    """.split()
)

_TOKEN = re.compile(r"[a-z0-9]+(?:[./-][a-z0-9]+)*")


def sem_acentos(texto: str) -> str:
    decomposto = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in decomposto if not unicodedata.combining(c))


def tokenizar(texto: str, remover_stopwords: bool = True) -> list[str]:
    """Não parte "14.133" nem "1.234/2023"."""
    tokens = _TOKEN.findall(sem_acentos(texto.lower()))
    if remover_stopwords:
        tokens = [t for t in tokens if t not in STOPWORDS]
    return tokens
