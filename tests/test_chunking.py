from datetime import date

import pytest

from tcu_pactum.chunking import chunk_estrutural, chunk_fixo, chunk_semantico
from tcu_pactum.schema import Colegiado, Secao

from .conftest import acordao


def _longo():
    paragrafos = [f"{i}. " + " ".join(f"p{i}w{j}" for j in range(30)) for i in range(1, 11)]
    return acordao(1, 2024, Colegiado.PLENARIO, date(2024, 1, 1), voto=paragrafos,
                   relatorio=["Relato curto."])


def test_fixo_respeita_tamanho_e_sobreposicao():
    chunks = [c for c in chunk_fixo(_longo(), tamanho=100, sobreposicao=20)
              if c.secao == Secao.VOTO]
    assert all(len(c.texto.split()) <= 100 for c in chunks)
    primeiro, segundo = chunks[0].texto.split(), chunks[1].texto.split()
    assert primeiro[-20:] == segundo[:20]
    assert " ".join(c.texto for c in chunks).split()[-1] == "p10w29"


def test_fixo_rejeita_sobreposicao_maior_que_tamanho():
    with pytest.raises(ValueError):
        chunk_fixo(_longo(), tamanho=50, sobreposicao=50)


def test_estrutural_nao_corta_paragrafo_nem_mistura_secoes():
    chunks = chunk_estrutural(_longo(), maximo=100)
    voto = [c for c in chunks if c.secao == Secao.VOTO]
    assert all(c.texto.count("\n") + 1 == len(c.texto.split("\n")) for c in voto)
    assert [c.paragrafos for c in voto] == [(0, 2), (3, 5), (6, 8), (9, 9)]
    assert {c.secao for c in chunks} == {Secao.VOTO, Secao.RELATORIO}
    assert len({c.id for c in chunks}) == len(chunks)


def test_estrutural_subdivide_paragrafo_gigante():
    a = acordao(2, 2024, Colegiado.PLENARIO, date(2024, 1, 1), voto=["x " * 250])
    chunks = chunk_estrutural(a, maximo=100, sobreposicao=10)
    assert len(chunks) == 3
    assert all(c.paragrafos == (0, 0) for c in chunks)


def test_semantico_corta_na_mudanca_de_assunto(embedder):
    voto = [
        "atestado capacidade técnica quantitativo mínimo atestado",
        "atestado capacidade técnica parcela relevante atestado",
        "atestado técnica quantitativo capacidade atestado",
        "reajuste contratual índice data-base cláusula reajuste",
        "reajuste índice cláusula contratual data-base reajuste",
    ]
    a = acordao(3, 2024, Colegiado.PLENARIO, date(2024, 1, 1), voto=voto)
    chunks = chunk_semantico(a, embedder, percentil=90, maximo=400)
    assert [c.paragrafos for c in chunks] == [(0, 2), (3, 4)]


def test_cabecalho_contextual(chunks):
    c = chunks[0]
    assert c.texto_indexavel().startswith("Acórdão 1234/2022-Plenário | Sessão de 10/05/2022")
    assert "Seção: Voto" in c.cabecalho()
