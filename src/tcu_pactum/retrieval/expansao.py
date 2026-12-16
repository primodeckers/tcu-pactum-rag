"""Segunda consulta para perguntas com mais de um alvo.

A pergunta inteira segue. Se ela coordena duas perguntas ("…, e quais…"),
cada parte também é buscada. As listas passam pelo rerank de sempre e
depois se fundem por RRF.
"""

from __future__ import annotations

import re

from tcu_pactum.retrieval.base import Buscador
from tcu_pactum.retrieval.fusao import rrf
from tcu_pactum.schema import Candidato, Filtros

_CORTE = re.compile(
    r"\s*,?\s+e\s+(?=quais|como|quando|qual|onde|que)\b",
    re.IGNORECASE,
)


def expandir(pergunta: str) -> list[str]:
    texto = " ".join(pergunta.split())
    variantes = [texto]
    partes = [p.strip(" ?.;") for p in _CORTE.split(texto)]
    partes = [p for p in partes if len(p) >= 20]
    if len(partes) >= 2:
        for parte in partes:
            if parte not in variantes:
                variantes.append(parte)
    return variantes


def buscar_expandido(
    buscador: Buscador,
    pergunta: str,
    k: int,
    filtros: Filtros | None = None,
    extras: list[str] | None = None,
    k_rrf: int = 60,
) -> list[Candidato]:
    variantes = list(expandir(pergunta))
    for extra in extras or []:
        extra = " ".join(extra.split()).strip()
        if len(extra) >= 20 and extra not in variantes:
            variantes.append(extra)
    listas = [buscador.buscar(variante, k, filtros) for variante in variantes]
    if len(listas) == 1:
        return listas[0]
    return rrf(listas, k=k_rrf)[:k]
