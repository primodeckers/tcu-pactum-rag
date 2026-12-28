import pytest

from tcu_pactum.citacoes import extrair_citacoes, mesma_decisao
from tcu_pactum.schema import Colegiado, RefAcordao

P, C1, C2 = Colegiado.PLENARIO, Colegiado.PRIMEIRA_CAMARA, Colegiado.SEGUNDA_CAMARA


@pytest.mark.parametrize(
    ("texto", "esperado"),
    [
        ("o Acórdão 1.234/2023-TCU-Plenário", RefAcordao(numero=1234, ano=2023, colegiado=P)),
        ("Acórdão nº 567/2024 – Plenário", RefAcordao(numero=567, ano=2024, colegiado=P)),
        ("Acórdão 89/2023-TCU-2ª Câmara", RefAcordao(numero=89, ano=2023, colegiado=C2)),
        ("Acordao 2001/2025 - Primeira Câmara", RefAcordao(numero=2001, ano=2025, colegiado=C1)),
        ("vide AC 10/21-P", RefAcordao(numero=10, ano=2021, colegiado=P)),
        ("o Acórdão 300/2022 tratou do tema", RefAcordao(numero=300, ano=2022, colegiado=None)),
    ],
)
def test_formatos(texto, esperado):
    assert extrair_citacoes(texto) == [esperado]


def test_lista_de_acordaos_e_sem_repeticao():
    texto = (
        "Os Acórdãos 1.234/2023-Plenário, 567/2024-Plenário e 89/2023-2ª Câmara convergem. "
        "Reitero o Acórdão 1234/2023-TCU-Plenário."
    )
    assert [r.chave for r in extrair_citacoes(texto)] == [
        "1234/2023-Plenário",
        "567/2024-Plenário",
        "89/2023-Segunda Câmara",
    ]


def test_ignora_numero_de_lei_e_processo():
    texto = "Nos termos da Lei 14.133/2021 e do processo TC 025.264/2013-3, sem acórdão citado."
    assert extrair_citacoes(texto) == []


def test_mesma_decisao_exige_colegiado():
    gabarito = RefAcordao(numero=1, ano=2024, colegiado=P)
    assert mesma_decisao(RefAcordao(numero=1, ano=2024, colegiado=P), gabarito)
    assert not mesma_decisao(RefAcordao(numero=1, ano=2024, colegiado=C1), gabarito)
    assert not mesma_decisao(RefAcordao(numero=1, ano=2024), gabarito)


def test_markdown_em_negrito_e_italico():
    texto = (
        "Conforme o Acórdão **547/2026-Plenário** e, ainda, os Acórdãos **1.002/2026-Plenário** "
        "e __878/2026-Plenário__, além do Acórdão *89/2023-2ª Câmara*."
    )
    assert [r.chave for r in extrair_citacoes(texto)] == [
        "547/2026-Plenário",
        "1002/2026-Plenário",
        "878/2026-Plenário",
        "89/2023-Segunda Câmara",
    ]
