"""RRF, Cormack et al. 2009."""

from __future__ import annotations

from collections.abc import Sequence

from tcu_pactum.schema import Candidato


def rrf(listas: Sequence[Sequence[Candidato]], k: int = 60) -> list[Candidato]:
    """Soma 1/(k+posição) nas listas. Posição começa em 1."""
    scores: dict[str, float] = {}
    chunks: dict[str, Candidato] = {}
    for lista in listas:
        for posicao, candidato in enumerate(lista, start=1):
            cid = candidato.chunk.id
            scores[cid] = scores.get(cid, 0.0) + 1 / (k + posicao)
            chunks.setdefault(cid, candidato)
    ordem = sorted(scores, key=lambda cid: scores[cid], reverse=True)
    return [Candidato(chunk=chunks[cid].chunk, score=scores[cid], origem="rrf") for cid in ordem]
