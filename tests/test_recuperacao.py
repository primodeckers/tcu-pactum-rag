from datetime import date

import pytest

from tcu_pactum.retrieval.bm25 import BuscadorBM25
from tcu_pactum.retrieval.filtros_consulta import combinar, extrair_filtros
from tcu_pactum.retrieval.fusao import rrf
from tcu_pactum.retrieval.hibrida import BuscadorComRerank, BuscadorHibrido
from tcu_pactum.retrieval.texto import tokenizar
from tcu_pactum.schema import Candidato, Colegiado, Filtros, Regime, Secao


def test_tokenizar_preserva_numeros_de_lei():
    assert tokenizar("Na Lei nº 14.133/2021, o pregão é obrigatório.") == [
        "lei", "14.133/2021", "pregao", "obrigatorio",
    ]


def test_bm25_ranqueia_pelo_termo(chunks):
    bm25 = BuscadorBM25(chunks)
    (primeiro, *_) = bm25.buscar("prorrogação de serviço contínuo e vantajosidade", k=3)
    assert primeiro.chunk.ref.chave == "89/2023-Segunda Câmara"


def test_bm25_filtra_antes_de_ranquear(chunks):
    bm25 = BuscadorBM25(chunks)
    filtros = Filtros(secoes={Secao.VOTO}, data_inicio=date(2024, 1, 1))
    resultado = bm25.buscar("atestado de capacidade técnica", k=10, filtros=filtros)
    assert [c.chunk.ref.chave for c in resultado] == ["567/2024-Plenário"]


def test_rrf_soma_posicoes(chunks):
    a, b, c = (Candidato(chunk=ch, score=0) for ch in chunks[:3])
    fundido = rrf([[a, b], [b, c]], k=60)
    assert [x.chunk.id for x in fundido] == [b.chunk.id, a.chunk.id, c.chunk.id]
    assert fundido[0].score == pytest.approx(1 / 62 + 1 / 61)


@pytest.mark.parametrize(
    ("pergunta", "esperado"),
    [
        ("O que o Plenário decidiu sobre atestados?", {"colegiados": {Colegiado.PLENARIO}}),
        ("Entendimento da 2ª Câmara em 2023", {
            "colegiados": {Colegiado.SEGUNDA_CAMARA},
            "data_inicio": date(2023, 1, 1), "data_fim": date(2023, 12, 31)}),
        ("Decisões a partir de 2022 sobre reajuste", {"data_inicio": date(2022, 1, 1)}),
        ("Decisões após 2022", {"data_inicio": date(2023, 1, 1)}),
        ("Entre 2021 e 2023", {"data_inicio": date(2021, 1, 1), "data_fim": date(2023, 12, 31)}),
        ("Como a Lei 14.133 trata o atestado?", {"regimes": {Regime.LEI_14133, Regime.AMBOS}}),
        ("O que mudou da Lei 8.666 para a Lei 14.133?", {}),
    ],
)
def test_extrair_filtros(pergunta, esperado):
    assert extrair_filtros(pergunta) == Filtros(**esperado)


def test_combinar_prioriza_a_pergunta():
    base = Filtros(secoes={Secao.VOTO, Secao.ACORDAO}, colegiados={Colegiado.PLENARIO})
    extra = Filtros(colegiados={Colegiado.PRIMEIRA_CAMARA})
    assert combinar(base, extra) == Filtros(
        secoes={Secao.VOTO, Secao.ACORDAO}, colegiados={Colegiado.PRIMEIRA_CAMARA}
    )


class RerankerInverso:
    def pontuar(self, consulta, textos):
        return [float(-i) for i in range(len(textos))][::-1]


def test_hibrida_e_rerank(chunks):
    bm25 = BuscadorBM25(chunks)
    hibrida = BuscadorHibrido([bm25, BuscadorBM25(chunks, usar_cabecalho=False)])
    resultado = hibrida.buscar("atestado de capacidade técnica", k=2)
    assert len(resultado) == 2 and hibrida.nome == "hibrida(bm25+bm25)"

    rerank = BuscadorComRerank(hibrida, RerankerInverso(), k_candidatos=10)
    reordenado = rerank.buscar("atestado de capacidade técnica", k=10)
    base = hibrida.buscar("atestado de capacidade técnica", k=10)
    assert [c.chunk.id for c in reordenado] == [c.chunk.id for c in base][::-1]


def test_densa_qdrant_em_memoria_com_filtros(chunks, embedder):
    pytest.importorskip("qdrant_client")
    from tcu_pactum.retrieval.densa import indexar_em_memoria

    densa = indexar_em_memoria(chunks, embedder)
    (primeiro, *_) = densa.buscar("reajuste do contrato com índice e data-base", k=3)
    assert primeiro.chunk.ref.chave == "2001/2025-Primeira Câmara"

    filtros = Filtros(colegiados={Colegiado.PLENARIO}, regimes={Regime.LEI_14133})
    resultado = densa.buscar("atestado", k=10, filtros=filtros)
    assert {c.chunk.ref.chave for c in resultado} == {"567/2024-Plenário"}

    filtros = Filtros(data_fim=date(2022, 12, 31), secoes={Secao.RELATORIO})
    resultado = densa.buscar("atestado", k=10, filtros=filtros)
    assert [(c.chunk.ref.chave, c.chunk.secao) for c in resultado] == [
        ("1234/2022-Plenário", Secao.RELATORIO)
    ]
