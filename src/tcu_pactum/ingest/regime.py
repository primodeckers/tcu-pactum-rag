"""Marca 8.666, 14.133 ou ambos por menção no texto.

Conferir uma amostra antes de filtrar por esse campo.
"""

from __future__ import annotations

import re

from tcu_pactum.schema import Regime

_LEI_8666 = re.compile(r"\b8\.?666(?:\s*/\s*(?:19)?93)?\b")
_LEI_14133 = re.compile(
    r"\b14\.?133(?:\s*/\s*(?:20)?21)?\b|nova\s+lei\s+de\s+licita[çc][õo]es|\bNLLC\b",
    re.IGNORECASE,
)


def contar_mencoes(texto: str) -> tuple[int, int]:
    return len(_LEI_8666.findall(texto)), len(_LEI_14133.findall(texto))


def detectar_regime(texto: str, minimo: int = 1) -> Regime:
    """`minimo` é quantas menções precisam aparecer para contar a lei."""
    n8666, n14133 = contar_mencoes(texto)
    tem_8666, tem_14133 = n8666 >= minimo, n14133 >= minimo
    if tem_8666 and tem_14133:
        return Regime.AMBOS
    if tem_14133:
        return Regime.LEI_14133
    if tem_8666:
        return Regime.LEI_8666
    return Regime.NENHUM
