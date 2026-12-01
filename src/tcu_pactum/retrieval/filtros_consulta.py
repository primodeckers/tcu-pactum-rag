"""Tira data, colegiado e lei do texto da pergunta.

Erra para menos: um filtro a mais apaga o acórdão certo antes da nota, e isso só aparece no Recall.
"""

from __future__ import annotations

import re
from datetime import date

from tcu_pactum.ingest.regime import contar_mencoes
from tcu_pactum.schema import Colegiado, Filtros, Regime

_COLEGIADOS = [
    (re.compile(r"\bplen[áa]rio\b", re.I), Colegiado.PLENARIO),
    (re.compile(r"\b(?:1[ªa]|primeira)\s+c[âa]mara\b", re.I), Colegiado.PRIMEIRA_CAMARA),
    (re.compile(r"\b(?:2[ªa]|segunda)\s+c[âa]mara\b", re.I), Colegiado.SEGUNDA_CAMARA),
]
_ANO = r"((?:19|20)\d{2})"
_DESDE = re.compile(rf"\b(?:a\s+partir\s+de|desde|ap[óo]s|depois\s+de)\s+{_ANO}\b", re.I)
_ATE = re.compile(rf"\b(?:at[ée]|antes\s+de)\s+{_ANO}\b", re.I)
_ENTRE = re.compile(rf"\bentre\s+{_ANO}\s+e\s+{_ANO}\b", re.I)
_NO_ANO = re.compile(rf"\b(?:em|no\s+ano\s+de|durante)\s+{_ANO}\b", re.I)


def extrair_filtros(pergunta: str) -> Filtros:
    colegiados = {c for padrao, c in _COLEGIADOS if padrao.search(pergunta)}

    data_inicio = data_fim = None
    if m := _ENTRE.search(pergunta):
        data_inicio, data_fim = date(int(m[1]), 1, 1), date(int(m[2]), 12, 31)
    else:
        if m := _DESDE.search(pergunta):
            exclusivo = m[0].lower().startswith(("ap", "dep"))
            data_inicio = date(int(m[1]) + exclusivo, 1, 1)
        if m := _ATE.search(pergunta):
            exclusivo = m[0].lower().startswith("antes")
            data_fim = date(int(m[1]) - exclusivo, 12, 31)
        if not (data_inicio or data_fim) and (m := _NO_ANO.search(pergunta)):
            ano = int(m[1])
            data_inicio, data_fim = date(ano, 1, 1), date(ano, 12, 31)

    # As duas leis na mesma frase é pergunta de transição. Filtrar regime aqui zera o resultado.
    n8666, n14133 = contar_mencoes(pergunta)
    regimes = None
    if n14133 and not n8666:
        regimes = {Regime.LEI_14133, Regime.AMBOS}
    elif n8666 and not n14133:
        regimes = {Regime.LEI_8666, Regime.AMBOS}

    return Filtros(
        data_inicio=data_inicio,
        data_fim=data_fim,
        colegiados=colegiados or None,
        regimes=regimes,
    )


def combinar(base: Filtros | None, extra: Filtros | None) -> Filtros:
    """O que veio da pergunta cobre o que estava no YAML."""
    dados = (base or Filtros()).model_dump()
    for campo, valor in (extra or Filtros()).model_dump().items():
        if valor is not None:
            dados[campo] = valor
    return Filtros(**dados)
