"""Responde uma pergunta com o índice do YAML e um modelo do Ollama."""

from __future__ import annotations

import argparse
import time
from pathlib import Path

from indexar import RAIZ, colecao, diretorio_indice

from tcu_pactum.citacoes import extrair_citacoes, mesma_decisao
from tcu_pactum.config import carregar
from tcu_pactum.corpus import ler_jsonl
from tcu_pactum.generation.cliente import OllamaGerador
from tcu_pactum.generation.prompts import montar_mensagens
from tcu_pactum.pipeline import filtros_da_consulta, montar_buscador
from tcu_pactum.schema import Chunk


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pergunta")
    parser.add_argument("--config", type=Path, default=RAIZ / "configs" / "exemplo_estagio1.yaml")
    parser.add_argument("--modelo", default="qwen3:14b")
    parser.add_argument("--num-ctx", type=int, default=16384)
    parser.add_argument("--k", type=int, help="trechos no prompt; padrão é o k do YAML")
    parser.add_argument("--so-buscar", action="store_true")
    args = parser.parse_args()

    cfg = carregar(args.config)
    rec = cfg.recuperacao
    destino = diretorio_indice(cfg)

    inicio = time.perf_counter()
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
    buscador = montar_buscador(rec, chunks, cliente, colecao(cfg), embedder, reranker)
    print(f"{len(chunks)} chunks carregados em {time.perf_counter() - inicio:.0f} s")

    filtros = filtros_da_consulta(rec, args.pergunta)
    inicio = time.perf_counter()
    candidatos = buscador.buscar(args.pergunta, args.k or rec.k, filtros)
    print(f"\nBusca ({buscador.nome}) em {time.perf_counter() - inicio:.1f} s")
    print(f"Filtros: {filtros.model_dump(exclude_none=True)}")
    for i, c in enumerate(candidatos, start=1):
        ch = c.chunk
        print(f"  [{i}] {c.score:7.3f}  {ch.ref}  {ch.secao.value}  {ch.regime.value}")
    if args.so_buscar or not candidatos:
        return

    gerador = OllamaGerador(args.modelo, num_ctx=args.num_ctx)
    resposta = gerador.gerar(montar_mensagens(args.pergunta, candidatos))
    print(f"\nResposta ({args.modelo}):\n{resposta.texto}")
    print(
        f"\nTokens: entrada {resposta.tokens_entrada}, saída {resposta.tokens_saida}; "
        f"{resposta.latencia_s:.1f} s"
    )
    no_contexto = [c.chunk.ref for c in candidatos]
    for citada in extrair_citacoes(resposta.texto):
        if not any(mesma_decisao(citada, ref) for ref in no_contexto):
            print(f"Citação fora do contexto recuperado: {citada}")


if __name__ == "__main__":
    main()
