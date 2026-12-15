"""Monta a busca descrita no YAML. O assistente e o executor usam a mesma montagem."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from tcu_pactum.config import ExperimentoConfig, RecuperacaoConfig
from tcu_pactum.embeddings import Embedder
from tcu_pactum.retrieval.base import Buscador
from tcu_pactum.retrieval.bm25 import BuscadorBM25
from tcu_pactum.retrieval.densa import BuscadorDenso
from tcu_pactum.retrieval.filtros_consulta import combinar, extrair_filtros
from tcu_pactum.retrieval.hibrida import BuscadorComRerank, BuscadorHibrido, Reranker
from tcu_pactum.schema import Chunk, Filtros


def diretorio_indice(cfg: ExperimentoConfig, raiz: Path | str = ".") -> Path:
    return Path(raiz) / "data" / "indices" / cfg.nome


def colecao(cfg: ExperimentoConfig) -> str:
    return (cfg.recuperacao.embedding or "bm25").replace("/", "__")


def carregar_buscador(cfg: ExperimentoConfig, raiz: Path | str = ".") -> Buscador:
    """Lê o índice gravado por scripts/indexar.py. Os modelos vão para a GPU."""
    from tcu_pactum.corpus import ler_jsonl

    rec = cfg.recuperacao
    destino = diretorio_indice(cfg, raiz)
    chunks = list(ler_jsonl(destino / "chunks.jsonl", Chunk))
    cliente = embedder = reranker = None
    if rec.variante != "bm25":
        from qdrant_client import QdrantClient

        from tcu_pactum.embeddings import EmbedderST

        cliente = QdrantClient(path=str(destino / "qdrant"))
        embedder = EmbedderST(rec.embedding, dispositivo="cuda", fp16=True)
    if rec.variante == "hibrida_rerank":
        from tcu_pactum.retrieval.hibrida import CrossEncoderST

        reranker = CrossEncoderST(rec.reranker, dispositivo="cuda")
    return montar_buscador(rec, chunks, cliente, colecao(cfg), embedder, reranker)


def montar_buscador(
    cfg: RecuperacaoConfig,
    chunks: Sequence[Chunk],
    cliente_qdrant=None,
    colecao: str = "",
    embedder: Embedder | None = None,
    reranker: Reranker | None = None,
) -> Buscador:
    if cfg.variante == "bm25":
        return BuscadorBM25(chunks)
    if cliente_qdrant is None or embedder is None:
        raise ValueError(f"a variante {cfg.variante} precisa do Qdrant e do embedder")
    densa = BuscadorDenso(cliente_qdrant, colecao, embedder)
    if cfg.variante == "densa":
        return densa
    hibrida = BuscadorHibrido([BuscadorBM25(chunks), densa], cfg.k_candidatos, cfg.k_rrf)
    if cfg.variante == "hibrida":
        return hibrida
    if reranker is None:
        raise ValueError("a variante hibrida_rerank precisa do reranker")
    return BuscadorComRerank(hibrida, reranker, cfg.k_candidatos)


def filtros_da_consulta(cfg: RecuperacaoConfig, pergunta: str) -> Filtros:
    fixos = cfg.filtros.fixos
    if not cfg.filtros.extrair_da_pergunta:
        return fixos
    return combinar(fixos, extrair_filtros(pergunta))
