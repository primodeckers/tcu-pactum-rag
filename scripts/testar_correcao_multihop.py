"""Teste, fora da produção, de duas correções nos multi-hop fora do top 30.

1. Termos alternativos gerados do texto do acórdão, anexados só na cópia em memória.
2. Reescrita da pergunta na hora da busca.

Não grava no índice e não muda a rota da consulta.
"""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path

from tcu_pactum.config import carregar
from tcu_pactum.corpus import ler_jsonl
from tcu_pactum.pipeline import carregar_buscador, diretorio_indice, filtros_da_consulta
from tcu_pactum.retrieval.bm25 import BuscadorBM25
from tcu_pactum.retrieval.fusao import rrf
from tcu_pactum.retrieval.hibrida import reranquear
from tcu_pactum.schema import Chunk, ItemGolden, RefAcordao

PROFUNDIDADE = 50
TOP = 30
MODELO = "gemma2:9b"


def ollama(pergunta_sistema: str, user: str) -> str:
    corpo = {
        "model": MODELO,
        "stream": False,
        "keep_alive": "10m",
        "messages": [
            {"role": "system", "content": pergunta_sistema},
            {"role": "user", "content": user},
        ],
        "options": {"temperature": 0, "num_predict": 80},
    }
    req = urllib.request.Request(
        "http://127.0.0.1:11434/api/chat",
        data=json.dumps(corpo).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        texto = json.load(resp)["message"]["content"].strip()
    return texto


def descarregar() -> None:
    try:
        urllib.request.urlopen(
            urllib.request.Request(
                "http://127.0.0.1:11434/api/generate",
                data=json.dumps({"model": MODELO, "keep_alive": 0}).encode(),
                headers={"Content-Type": "application/json"},
            ),
            timeout=30,
        )
    except OSError:
        pass


def posicao(candidatos, ref: RefAcordao) -> str:
    vistos: list[RefAcordao] = []
    for i, c in enumerate(candidatos, 1):
        if c.chunk.ref not in vistos:
            vistos.append(c.chunk.ref)
        if c.chunk.ref == ref:
            return f"chunk={i} acordao={len(vistos)}"
    return "fora"


def termos_do_acordao(chunks: list[Chunk]) -> str:
    texto = "\n".join(c.texto for c in chunks)[:1800]
    bruto = ollama(
        "Liste termos jurídicos alternativos que este acórdão já usa para a tese dele. "
        "Uma linha, sem explicar e sem inventar número de acórdão.",
        texto,
    )
    return bruto.splitlines()[0].strip(" \"'`") if bruto else ""


def reescrever(pergunta: str) -> list[str]:
    bruto = ollama(
        "Reescreva a pergunta em duas buscas curtas, separadas por ponto e vírgula. "
        "Sem número de acórdão e sem explicação.",
        pergunta,
    )
    partes = []
    for linha in bruto.splitlines():
        for pedaco in linha.split(";"):
            pedaco = pedaco.strip(" \"'`")
            if len(pedaco) >= 20:
                partes.append(pedaco)
    variantes = [pergunta]
    for parte in partes:
        if parte not in variantes:
            variantes.append(parte)
    return variantes


def main() -> None:
    cfg = carregar("configs/exemplo_estagio1.yaml")
    itens = [i for i in ler_jsonl(cfg.golden, ItemGolden) if str(i.tipo) == "multi_hop"]
    chunks = list(ler_jsonl(diretorio_indice(cfg) / "chunks.jsonl", Chunk))
    por_ref: dict[RefAcordao, list[Chunk]] = {}
    for c in chunks:
        por_ref.setdefault(c.ref, []).append(c)

    alvos = []
    for item in itens:
        fora = []
        for g in item.acordaos_suporte:
            # o diagnóstico já mostrou quem passa de 30; confirmamos de novo na busca
            fora.append(g)
        alvos.append(item)

    print("gerando termos e reescritas", flush=True)
    termos: dict[RefAcordao, str] = {}
    reescritas: dict[str, list[str]] = {}
    for item in alvos:
        reescritas[item.id] = reescrever(item.pergunta)
        print(f"QUERY {item.id}: {reescritas[item.id]}", flush=True)
        for g in item.acordaos_suporte:
            if g not in termos:
                termos[g] = termos_do_acordao(por_ref.get(g, [])[:3])
                print(f"TERMOS {g.chave}: {termos[g]}", flush=True)
    descarregar()

    enriquecidos = []
    for c in chunks:
        extra = termos.get(c.ref)
        if extra:
            enriquecidos.append(c.model_copy(update={"texto": c.texto + "\n" + extra}))
        else:
            enriquecidos.append(c)
    bm25 = BuscadorBM25(enriquecidos)

    buscador = carregar_buscador(cfg)
    densa = buscador.base.buscadores[1]
    reranker = buscador.reranker

    for item in alvos:
        filtros = filtros_da_consulta(cfg.recuperacao, item.pergunta)
        base = buscador.buscar(item.pergunta, PROFUNDIDADE, filtros)
        listas = [buscador.buscar(v, PROFUNDIDADE, filtros) for v in reescritas[item.id]]
        reformulada = rrf(listas)[:PROFUNDIDADE]
        hibrida = rrf(
            [
                bm25.buscar(item.pergunta, PROFUNDIDADE, filtros),
                densa.buscar(item.pergunta, PROFUNDIDADE, filtros),
            ]
        )
        enriquecida = reranquear(
            reranker, item.pergunta, hibrida, PROFUNDIDADE, origem="indice-enriquecido"
        )
        print(f"ITEM {item.id}", flush=True)
        for g in item.acordaos_suporte:
            print(
                f"  {g.chave} base={posicao(base, g)} "
                f"query={posicao(reformulada, g)} indice={posicao(enriquecida, g)}",
                flush=True,
            )


if __name__ == "__main__":
    main()
