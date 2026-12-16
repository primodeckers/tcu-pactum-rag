"""Junta buscas com RRF e, se tiver, passa o cross-encoder."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from tcu_pactum.retrieval.base import Buscador
from tcu_pactum.retrieval.fusao import rrf
from tcu_pactum.schema import Candidato, Filtros


class BuscadorHibrido:
    """Cada busca devolve `k_candidatos` já filtrados; o RRF junta."""

    def __init__(
        self, buscadores: Sequence[Buscador], k_candidatos: int = 50, k_rrf: int = 60
    ) -> None:
        self.buscadores = list(buscadores)
        self.k_candidatos = k_candidatos
        self.k_rrf = k_rrf
        self.nome = "hibrida(" + "+".join(b.nome for b in self.buscadores) + ")"

    def buscar(self, consulta: str, k: int, filtros: Filtros | None = None) -> list[Candidato]:
        listas = [b.buscar(consulta, self.k_candidatos, filtros) for b in self.buscadores]
        return rrf(listas, k=self.k_rrf)[:k]


class Reranker(Protocol):
    def pontuar(self, consulta: str, textos: Sequence[str]) -> list[float]: ...


class CrossEncoderST:
    """Cross-encoder do sentence-transformers. Precisa do extra `gpu`."""

    def __init__(self, modelo: str, dispositivo: str | None = None, lote: int = 16) -> None:
        from sentence_transformers import CrossEncoder

        self._modelo = CrossEncoder(modelo, device=dispositivo)
        self._lote = lote

    def pontuar(self, consulta: str, textos: Sequence[str]) -> list[float]:
        pares = [(consulta, t) for t in textos]
        return self._modelo.predict(pares, batch_size=self._lote).tolist()


class BuscadorComRerank:
    """Um passe do cross-encoder sobre os candidatos híbridos.

    A rota de produção devolve os `k` primeiros depois desse passe.
    O corte `pool` de `reranquear` é só do experimento de segundo passe.
    """

    def __init__(self, base: Buscador, reranker: Reranker, k_candidatos: int = 50) -> None:
        self.base = base
        self.reranker = reranker
        self.k_candidatos = k_candidatos
        self.nome = f"{base.nome}+rerank"

    def buscar(self, consulta: str, k: int, filtros: Filtros | None = None) -> list[Candidato]:
        candidatos = self.base.buscar(consulta, self.k_candidatos, filtros)
        if not candidatos:
            return []
        return reranquear(self.reranker, consulta, candidatos, k, self.nome)


def reranquear(
    reranker: Reranker,
    consulta: str,
    candidatos: Sequence[Candidato],
    k: int,
    origem: str = "rerank",
    pool: int | None = None,
) -> list[Candidato]:
    """Reordena o topo com o cross-encoder. A consulta é a pergunta original."""
    topo = list(candidatos if pool is None else candidatos[:pool])
    if not topo:
        return []
    scores = reranker.pontuar(consulta, [c.chunk.texto_indexavel() for c in topo])
    ordem = sorted(zip(scores, topo, strict=True), key=lambda par: par[0], reverse=True)
    return [Candidato(chunk=c.chunk, score=float(s), origem=origem) for s, c in ordem[:k]]
