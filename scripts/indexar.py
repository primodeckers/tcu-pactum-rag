"""Gera os chunks do corpus e indexa no Qdrant em disco, conforme o YAML do experimento.

Só entram as seções do filtro fixo da configuração. Trocar esse filtro exige reindexar.
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

from tcu_pactum.chunking import chunk_estrutural, chunk_fixo, chunk_semantico
from tcu_pactum.config import ExperimentoConfig, carregar
from tcu_pactum.corpus import gravar_jsonl, ler_jsonl
from tcu_pactum.embeddings import EmbedderST
from tcu_pactum.schema import Acordao, Chunk

RAIZ = Path(__file__).parents[1]


def diretorio_indice(cfg: ExperimentoConfig) -> Path:
    return RAIZ / "data" / "indices" / cfg.nome


def colecao(cfg: ExperimentoConfig) -> str:
    return (cfg.recuperacao.embedding or "bm25").replace("/", "__")


def gerar_chunks(cfg: ExperimentoConfig, embedder: EmbedderST | None) -> list[Chunk]:
    c = cfg.chunking
    secoes = cfg.recuperacao.filtros.fixos.secoes
    chunks: list[Chunk] = []
    for acordao in ler_jsonl(RAIZ / cfg.corpus, Acordao):
        if secoes:
            acordao.secoes = {s: p for s, p in acordao.secoes.items() if s in secoes}
        if c.estrategia == "fixo":
            chunks += chunk_fixo(acordao, c.tamanho, c.sobreposicao)
        elif c.estrategia == "estrutural":
            chunks += chunk_estrutural(acordao, c.tamanho, c.sobreposicao)
        else:
            chunks += chunk_semantico(acordao, embedder, c.percentil, c.tamanho, c.sobreposicao)
    return chunks


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=RAIZ / "configs" / "exemplo_estagio1.yaml")
    parser.add_argument("--recriar", action="store_true", help="apaga a coleção antes")
    args = parser.parse_args()

    cfg = carregar(args.config)
    destino = diretorio_indice(cfg)
    embedder = None
    if cfg.recuperacao.embedding:
        embedder = EmbedderST(cfg.recuperacao.embedding, dispositivo="cuda", lote=64, fp16=True)

    inicio = time.perf_counter()
    chunks = gerar_chunks(cfg, embedder)
    gravar_jsonl(chunks, destino / "chunks.jsonl")
    print(f"{len(chunks)} chunks em {time.perf_counter() - inicio:.0f} s", flush=True)

    if embedder is None:
        return

    from qdrant_client import QdrantClient

    from tcu_pactum.retrieval.densa import BuscadorDenso

    buscador = BuscadorDenso(QdrantClient(path=str(destino / "qdrant")), colecao(cfg), embedder)
    buscador.criar_colecao(recriar=args.recriar)
    inicio = time.perf_counter()
    total = buscador.indexar(chunks, lote=2048)
    print(f"{total} vetores em {time.perf_counter() - inicio:.0f} s -> {destino}")


if __name__ == "__main__":
    main()
