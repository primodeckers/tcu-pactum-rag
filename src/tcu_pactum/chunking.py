"""Parte o acórdão em pedaços. Tamanho contado em palavras, não em tokens."""

from __future__ import annotations

import math
from collections.abc import Callable, Iterator

from tcu_pactum.embeddings import Embedder
from tcu_pactum.schema import Acordao, Chunk, Secao

Estrategia = Callable[[Acordao], list[Chunk]]


def _novo_chunk(acordao: Acordao, secao: Secao, indice: int, texto: str, p0: int, p1: int):
    return Chunk(
        id=f"{acordao.key}:{secao.name.lower()}:{indice}",
        texto=texto,
        ref=acordao.ref,
        secao=secao,
        data_sessao=acordao.data_sessao,
        relator=acordao.relator,
        regime=acordao.regime,
        paragrafos=(p0, p1),
    )


def _janelas(n: int, tamanho: int, sobreposicao: int) -> Iterator[tuple[int, int]]:
    if sobreposicao >= tamanho:
        raise ValueError("a sobreposição precisa ser menor que o tamanho do chunk")
    passo = tamanho - sobreposicao
    inicio = 0
    while inicio < n:
        fim = min(inicio + tamanho, n)
        yield inicio, fim
        if fim == n:
            break
        inicio += passo


def chunk_fixo(acordao: Acordao, tamanho: int = 300, sobreposicao: int = 50) -> list[Chunk]:
    chunks: list[Chunk] = []
    for secao, paragrafos in acordao.secoes.items():
        palavras: list[str] = []
        origem: list[int] = []
        for i, paragrafo in enumerate(paragrafos):
            for palavra in paragrafo.split():
                palavras.append(palavra)
                origem.append(i)
        for indice, (ini, fim) in enumerate(_janelas(len(palavras), tamanho, sobreposicao)):
            texto = " ".join(palavras[ini:fim])
            chunks.append(_novo_chunk(acordao, secao, indice, texto, origem[ini], origem[fim - 1]))
    return chunks


def _agrupar(
    acordao: Acordao,
    secao: Secao,
    paragrafos: list[str],
    cortes: set[int],
    maximo: int,
    sobreposicao: int,
) -> list[Chunk]:
    """Agrupa parágrafos até `maximo` palavras. Parágrafo maior que isso é fatiado."""
    chunks: list[Chunk] = []
    grupo: list[int] = []
    tamanho = 0

    def emitir() -> None:
        nonlocal grupo, tamanho
        if grupo:
            texto = "\n".join(paragrafos[i] for i in grupo)
            chunks.append(_novo_chunk(acordao, secao, len(chunks), texto, grupo[0], grupo[-1]))
        grupo, tamanho = [], 0

    for i, paragrafo in enumerate(paragrafos):
        n = len(paragrafo.split())
        if n > maximo:
            emitir()
            palavras = paragrafo.split()
            for ini, fim in _janelas(n, maximo, sobreposicao):
                texto = " ".join(palavras[ini:fim])
                chunks.append(_novo_chunk(acordao, secao, len(chunks), texto, i, i))
            continue
        if grupo and (i in cortes or tamanho + n > maximo):
            emitir()
        grupo.append(i)
        tamanho += n
    emitir()
    return chunks


def chunk_estrutural(acordao: Acordao, maximo: int = 400, sobreposicao: int = 50) -> list[Chunk]:
    """Não mistura Relatório, Voto e Acórdão, e evita cortar no meio do parágrafo."""
    chunks: list[Chunk] = []
    for secao, paragrafos in acordao.secoes.items():
        chunks += _agrupar(acordao, secao, paragrafos, set(), maximo, sobreposicao)
    return chunks


def _cosseno(a: list[float], b: list[float]) -> float:
    num = sum(x * y for x, y in zip(a, b, strict=True))
    den = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return num / den if den else 0.0


def _percentil(valores: list[float], p: float) -> float:
    ordenados = sorted(valores)
    pos = (len(ordenados) - 1) * p / 100
    baixo, alto = math.floor(pos), math.ceil(pos)
    return ordenados[baixo] + (ordenados[alto] - ordenados[baixo]) * (pos - baixo)


def chunk_semantico(
    acordao: Acordao,
    embedder: Embedder,
    percentil: float = 95,
    maximo: int = 400,
    sobreposicao: int = 50,
) -> list[Chunk]:
    """Corta onde a distância entre parágrafos vizinhos passa do percentil."""
    chunks: list[Chunk] = []
    for secao, paragrafos in acordao.secoes.items():
        cortes: set[int] = set()
        if len(paragrafos) > 2:
            vetores = embedder.embedar_documentos(paragrafos)
            distancias = [1 - _cosseno(vetores[i - 1], vetores[i]) for i in range(1, len(vetores))]
            limiar = _percentil(distancias, percentil)
            cortes = {i + 1 for i, d in enumerate(distancias) if d >= limiar and d > 0}
        chunks += _agrupar(acordao, secao, paragrafos, cortes, maximo, sobreposicao)
    return chunks
