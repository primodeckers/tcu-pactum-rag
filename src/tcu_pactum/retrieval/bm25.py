"""BM25 em memória. O filtro de metadado entra antes da nota."""

from __future__ import annotations

import heapq
import math
from collections import Counter, defaultdict
from collections.abc import Sequence

from tcu_pactum.retrieval.texto import tokenizar
from tcu_pactum.schema import Candidato, Chunk, Filtros


class BuscadorBM25:
    nome = "bm25"

    def __init__(
        self,
        chunks: Sequence[Chunk],
        k1: float = 1.5,
        b: float = 0.75,
        usar_cabecalho: bool = True,
    ) -> None:
        self.chunks = list(chunks)
        self.k1, self.b = k1, b
        self._postings: dict[str, list[tuple[int, int]]] = defaultdict(list)
        self._tamanhos: list[int] = []
        for i, chunk in enumerate(self.chunks):
            texto = chunk.texto_indexavel() if usar_cabecalho else chunk.texto
            termos = tokenizar(texto)
            self._tamanhos.append(len(termos))
            for termo, freq in Counter(termos).items():
                self._postings[termo].append((i, freq))
        n = len(self.chunks)
        self._media = sum(self._tamanhos) / n if n else 0.0
        self._idf = {
            termo: math.log(1 + (n - len(p) + 0.5) / (len(p) + 0.5))
            for termo, p in self._postings.items()
        }

    def buscar(self, consulta: str, k: int, filtros: Filtros | None = None) -> list[Candidato]:
        aceitos: dict[int, bool] = {}

        def aceita(i: int) -> bool:
            if filtros is None or filtros.vazio():
                return True
            if i not in aceitos:
                aceitos[i] = filtros.aceita(self.chunks[i])
            return aceitos[i]

        scores: dict[int, float] = defaultdict(float)
        for termo in set(tokenizar(consulta)):
            idf = self._idf.get(termo)
            if idf is None:
                continue
            for i, freq in self._postings[termo]:
                if not aceita(i):
                    continue
                norma = self.k1 * (1 - self.b + self.b * self._tamanhos[i] / self._media)
                scores[i] += idf * freq * (self.k1 + 1) / (freq + norma)

        melhores = heapq.nlargest(k, scores.items(), key=lambda par: par[1])
        return [Candidato(chunk=self.chunks[i], score=s, origem=self.nome) for i, s in melhores]
