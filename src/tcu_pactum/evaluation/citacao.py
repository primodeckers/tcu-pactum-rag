"""Confere se o acórdão citado na resposta é o do gabarito."""

from __future__ import annotations

from collections.abc import Collection, Sequence

from pydantic import BaseModel

from tcu_pactum.citacoes import extrair_citacoes, mesma_decisao
from tcu_pactum.schema import RefAcordao


class AvaliacaoCitacao(BaseModel):
    citadas: list[RefAcordao]
    corretas: int
    precisao: float | None
    revocacao: float | None
    ambiguas: int
    """Sem colegiado. O número recomeça por colegiado, então não dá para saber qual é."""
    fora_do_contexto: int
    """Citou acórdão que não estava nos trechos recuperados."""
    inexistentes: int | None
    """Não existe no corpus. None se o corpus não foi passado."""


def _contem(ref: RefAcordao, conjunto: Collection[RefAcordao]) -> bool:
    if ref.colegiado is None:
        return any(r.numero == ref.numero and r.ano == ref.ano for r in conjunto)
    return ref in conjunto


def avaliar_citacoes(
    resposta: str,
    gabarito: Sequence[RefAcordao],
    contexto: Collection[RefAcordao],
    corpus: Collection[RefAcordao] | None = None,
) -> AvaliacaoCitacao:
    citadas = extrair_citacoes(resposta)
    corretas = sum(any(mesma_decisao(c, g) for g in gabarito) for c in citadas)
    gabarito_citado = sum(any(mesma_decisao(c, g) for c in citadas) for g in set(gabarito))
    return AvaliacaoCitacao(
        citadas=citadas,
        corretas=corretas,
        precisao=corretas / len(citadas) if citadas else None,
        revocacao=gabarito_citado / len(set(gabarito)) if gabarito else None,
        ambiguas=sum(c.colegiado is None for c in citadas),
        fora_do_contexto=sum(not _contem(c, contexto) for c in citadas),
        inexistentes=None if corpus is None else sum(not _contem(c, corpus) for c in citadas),
    )
