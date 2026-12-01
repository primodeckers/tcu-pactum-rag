"""Busca no Qdrant. O filtro vai dentro da query, não depois."""

from __future__ import annotations

import uuid
from collections.abc import Iterable, Sequence
from itertools import batched

from tcu_pactum.embeddings import Embedder
from tcu_pactum.schema import Candidato, Chunk, Filtros


def _data_int(d) -> int:
    return d.year * 10000 + d.month * 100 + d.day


def _payload(chunk: Chunk) -> dict:
    return {
        "chunk": chunk.model_dump(mode="json"),
        "colegiado": chunk.ref.colegiado.value if chunk.ref.colegiado else None,
        "secao": chunk.secao.value,
        "regime": chunk.regime.value,
        "data": _data_int(chunk.data_sessao),
    }


def filtro_qdrant(filtros: Filtros | None):
    from qdrant_client import models

    if filtros is None or filtros.vazio():
        return None
    condicoes = []
    if filtros.data_inicio or filtros.data_fim:
        condicoes.append(
            models.FieldCondition(
                key="data",
                range=models.Range(
                    gte=_data_int(filtros.data_inicio) if filtros.data_inicio else None,
                    lte=_data_int(filtros.data_fim) if filtros.data_fim else None,
                ),
            )
        )
    for campo, valores in (
        ("colegiado", filtros.colegiados),
        ("secao", filtros.secoes),
        ("regime", filtros.regimes),
    ):
        if valores:
            condicoes.append(
                models.FieldCondition(
                    key=campo, match=models.MatchAny(any=sorted(v.value for v in valores))
                )
            )
    return models.Filter(must=condicoes)


class BuscadorDenso:
    def __init__(self, cliente, colecao: str, embedder: Embedder, nome: str = "densa") -> None:
        self.cliente = cliente
        self.colecao = colecao
        self.embedder = embedder
        self.nome = nome

    def criar_colecao(self, recriar: bool = False) -> None:
        from qdrant_client import models

        if self.cliente.collection_exists(self.colecao):
            if not recriar:
                return
            self.cliente.delete_collection(self.colecao)
        self.cliente.create_collection(
            self.colecao,
            vectors_config=models.VectorParams(
                size=self.embedder.dimensao, distance=models.Distance.COSINE
            ),
        )
        for campo, tipo in (
            ("colegiado", models.PayloadSchemaType.KEYWORD),
            ("secao", models.PayloadSchemaType.KEYWORD),
            ("regime", models.PayloadSchemaType.KEYWORD),
            ("data", models.PayloadSchemaType.INTEGER),
        ):
            self.cliente.create_payload_index(self.colecao, campo, tipo)

    def indexar(self, chunks: Iterable[Chunk], lote: int = 256) -> int:
        from qdrant_client import models

        total = 0
        for grupo in batched(chunks, lote):
            vetores = self.embedder.embedar_documentos([c.texto_indexavel() for c in grupo])
            self.cliente.upsert(
                self.colecao,
                points=[
                    models.PointStruct(
                        id=str(uuid.uuid5(uuid.NAMESPACE_URL, c.id)),
                        vector=v,
                        payload=_payload(c),
                    )
                    for c, v in zip(grupo, vetores, strict=True)
                ],
            )
            total += len(grupo)
        return total

    def buscar(self, consulta: str, k: int, filtros: Filtros | None = None) -> list[Candidato]:
        vetor = self.embedder.embedar_consultas([consulta])[0]
        resposta = self.cliente.query_points(
            self.colecao,
            query=vetor,
            query_filter=filtro_qdrant(filtros),
            limit=k,
            with_payload=True,
        )
        return [
            Candidato(
                chunk=Chunk.model_validate(p.payload["chunk"]), score=p.score, origem=self.nome
            )
            for p in resposta.points
        ]


def indexar_em_memoria(chunks: Sequence[Chunk], embedder: Embedder) -> BuscadorDenso:
    """Qdrant em memória, para teste e para amostra."""
    from qdrant_client import QdrantClient

    buscador = BuscadorDenso(QdrantClient(":memory:"), "amostra", embedder)
    buscador.criar_colecao()
    buscador.indexar(chunks)
    return buscador
