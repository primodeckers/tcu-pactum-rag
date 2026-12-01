"""Vê se a resposta se absteve, por umas frases fixas."""

from __future__ import annotations

import re
from collections.abc import Sequence

from tcu_pactum.generation.prompts import FRASE_ABSTENCAO
from tcu_pactum.retrieval.texto import sem_acentos
from tcu_pactum.schema import TipoPergunta

_PADROES = [
    re.compile(p)
    for p in (
        r"nao (?:encontrei|ha|foram encontrados?|localizei)[^.]{0,80}"
        r"(?:fundamento|respaldo|informac|trechos?|elementos?)",
        r"(?:os|nos) (?:trechos|acordaos|documentos) (?:recuperados|fornecidos)[^.]{0,60}"
        r"nao (?:permitem|tratam|abordam|contem|respondem)",
        r"nao (?:e|seria) possivel responder",
    )
]


def _normalizar(texto: str) -> str:
    return re.sub(r"\s+", " ", sem_acentos(texto.lower())).strip()


def eh_abstencao(resposta: str) -> bool:
    """Caso duvidoso fica para a revisão, não tenta adivinhar."""
    texto = _normalizar(resposta)
    if _normalizar(FRASE_ABSTENCAO) in texto:
        return True
    return any(p.search(texto) for p in _PADROES)


def taxas(respostas: Sequence[str], tipos: Sequence[TipoPergunta]) -> dict[str, float | None]:
    """Correta: absteve numa pergunta fora de escopo. Indevida: absteve tendo o que responder."""
    fora = [eh_abstencao(r) for r, t in zip(respostas, tipos, strict=True)
            if t == TipoPergunta.FORA_DE_ESCOPO]
    dentro = [eh_abstencao(r) for r, t in zip(respostas, tipos, strict=True)
              if t != TipoPergunta.FORA_DE_ESCOPO]
    return {
        "abstencao_correta": sum(fora) / len(fora) if fora else None,
        "abstencao_indevida": sum(dentro) / len(dentro) if dentro else None,
    }
