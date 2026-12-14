"""Recorte de licitações e contratos.

Entra quem cita a 8.666 ou a 14.133 no Voto ou no Acórdão, ou fala de licitação no assunto
ou no sumário. "Contrato" sozinho não basta: puxa tomada de contas de convênio e pessoal.
"""

from __future__ import annotations

import re

from tcu_pactum.schema import Acordao, Regime, Secao

_LICITACAO = re.compile(
    r"licita|preg[ãa]o|inexigib|dispensa|registro\s+de\s+pre[çc]os|\b8\.?666\b|\b14\.?133\b",
    re.IGNORECASE,
)


def no_recorte(acordao: Acordao) -> bool:
    if acordao.regime != Regime.NENHUM:
        return True
    meta = "\n".join([acordao.assunto, *acordao.secoes.get(Secao.SUMARIO, [])])
    return bool(_LICITACAO.search(meta))
