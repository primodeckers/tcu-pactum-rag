"""Recall, hit e MRR por acórdão, não por chunk.

Vários chunks do mesmo acórdão contam uma vez, na posição do primeiro.
Recall@k é a fração do gabarito que aparece no top-k. Hit@k é 1 se aparecer algum.
"""

from __future__ import annotations

from collections.abc import Sequence
from statistics import mean

from tcu_pactum.schema import Candidato, RefAcordao


def acordaos_ranqueados(candidatos: Sequence[Candidato]) -> list[RefAcordao]:
    vistos: dict[RefAcordao, None] = {}
    for c in candidatos:
        vistos.setdefault(c.chunk.ref, None)
    return list(vistos)


def recall_at_k(ranking: Sequence[RefAcordao], gabarito: Sequence[RefAcordao], k: int) -> float:
    if not gabarito:
        raise ValueError("pergunta sem gabarito de recuperação (fora de escopo?)")
    topo = set(ranking[:k])
    return sum(g in topo for g in set(gabarito)) / len(set(gabarito))


def hit_at_k(ranking: Sequence[RefAcordao], gabarito: Sequence[RefAcordao], k: int) -> float:
    return float(any(g in set(ranking[:k]) for g in gabarito))


def reciprocal_rank(ranking: Sequence[RefAcordao], gabarito: Sequence[RefAcordao]) -> float:
    alvo = set(gabarito)
    for posicao, ref in enumerate(ranking, start=1):
        if ref in alvo:
            return 1 / posicao
    return 0.0


def resumir(
    rankings: Sequence[Sequence[RefAcordao]],
    gabaritos: Sequence[Sequence[RefAcordao]],
    ks: Sequence[int] = (1, 3, 5, 10, 20),
) -> dict[str, float]:
    """Média nas perguntas que têm gabarito. Fora de escopo fica de fora."""
    pares = list(zip(rankings, gabaritos, strict=True))
    resultado = {"mrr": mean(reciprocal_rank(r, g) for r, g in pares)}
    for k in ks:
        resultado[f"recall@{k}"] = mean(recall_at_k(r, g, k) for r, g in pares)
        resultado[f"hit@{k}"] = mean(hit_at_k(r, g, k) for r, g in pares)
    return resultado
