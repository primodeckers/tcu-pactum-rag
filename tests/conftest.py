from __future__ import annotations

import hashlib
import math
from collections.abc import Sequence
from datetime import date

import pytest

from tcu_pactum.chunking import chunk_estrutural
from tcu_pactum.retrieval.texto import tokenizar
from tcu_pactum.schema import Acordao, Colegiado, RefAcordao, Regime, Secao


def acordao(
    numero: int,
    ano: int,
    colegiado: Colegiado,
    data: date,
    voto: list[str],
    relatorio: list[str] | None = None,
    regime: Regime = Regime.NENHUM,
) -> Acordao:
    secoes = {Secao.VOTO: voto}
    if relatorio:
        secoes[Secao.RELATORIO] = relatorio
    return Acordao(
        ref=RefAcordao(numero=numero, ano=ano, colegiado=colegiado),
        key=f"ACORDAO-COMPLETO-{numero}{ano}{colegiado.name[0]}",
        data_sessao=data,
        relator="Ministro Fulano",
        regime=regime,
        secoes=secoes,
    )


@pytest.fixture
def corpus() -> list[Acordao]:
    return [
        acordao(
            1234, 2022, Colegiado.PLENARIO, date(2022, 5, 10),
            voto=["É irregular exigir atestado de capacidade técnica com quantitativo mínimo "
                  "superior a 50% do objeto licitado, salvo justificativa técnica."],
            relatorio=["A empresa representante alega que o pregão exigiu atestado excessivo."],
            regime=Regime.LEI_8666,
        ),
        acordao(
            567, 2024, Colegiado.PLENARIO, date(2024, 3, 6),
            voto=["Na Lei 14.133/2021, a exigência de atestados deve se limitar às parcelas de "
                  "maior relevância técnica ou valor significativo do objeto."],
            regime=Regime.LEI_14133,
        ),
        acordao(
            89, 2023, Colegiado.SEGUNDA_CAMARA, date(2023, 8, 22),
            voto=["A prorrogação de contrato de serviço contínuo depende de pesquisa de preços "
                  "que demonstre a vantajosidade da manutenção do ajuste."],
            regime=Regime.LEI_8666,
        ),
        acordao(
            2001, 2025, Colegiado.PRIMEIRA_CAMARA, date(2025, 2, 11),
            voto=["O reajuste do contrato pressupõe cláusula com índice e data-base definidos "
                  "no edital, nos termos da Lei 14.133/2021."],
            regime=Regime.LEI_14133,
        ),
    ]


@pytest.fixture
def chunks(corpus):
    return [c for a in corpus for c in chunk_estrutural(a, maximo=200)]


class EmbedderFalso:
    """Embedding falso, estável, sem baixar modelo."""

    dimensao = 64

    def _vetor(self, texto: str) -> list[float]:
        v = [0.0] * self.dimensao
        for t in tokenizar(texto):
            v[int(hashlib.md5(t.encode()).hexdigest(), 16) % self.dimensao] += 1.0
        norma = math.sqrt(sum(x * x for x in v)) or 1.0
        return [x / norma for x in v]

    def embedar_consultas(self, textos: Sequence[str]) -> list[list[float]]:
        return [self._vetor(t) for t in textos]

    def embedar_documentos(self, textos: Sequence[str]) -> list[list[float]]:
        return [self._vetor(t) for t in textos]


@pytest.fixture
def embedder() -> EmbedderFalso:
    return EmbedderFalso()
