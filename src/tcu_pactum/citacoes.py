"""Acha menção a acórdão do TCU num texto."""

from __future__ import annotations

import re

from tcu_pactum.schema import Colegiado, RefAcordao

_COLEGIADO = (
    r"Plen[áa]rio|P\b|"
    r"(?:1[ªao.]?|Primeira)\s*C[âa]mara|1C\b|"
    r"(?:2[ªao.]?|Segunda)\s*C[âa]mara|2C\b"
)
_NUMERO = r"\d{1,3}(?:\.\d{3})+|\d+"
_ITEM = (
    rf"(?:n[º°o.]\s*)?(?P<numero>{_NUMERO})\s*/\s*(?P<ano>\d{{4}}|\d{{2}})"
    rf"(?:\s*[-–—]\s*(?:TCU\s*[-–—]\s*)?(?P<colegiado>{_COLEGIADO}))?"
)
_ITEM_SEM_GRUPOS = re.sub(r"\?P<\w+>", "?:", _ITEM)
_LISTA = re.compile(
    rf"\b(?:Ac[óo]rd[ãa]os?|AC)\s+{_ITEM_SEM_GRUPOS}(?:\s*(?:,|\be\b)\s*{_ITEM_SEM_GRUPOS})*",
    re.IGNORECASE,
)
_ITEM_RE = re.compile(_ITEM, re.IGNORECASE)


def normalizar_colegiado(texto: str | None) -> Colegiado | None:
    if not texto:
        return None
    t = texto.strip().lower()
    if t.startswith("plen") or t == "p":
        return Colegiado.PLENARIO
    if t[0] == "1" or t.startswith("primeira"):
        return Colegiado.PRIMEIRA_CAMARA
    if t[0] == "2" or t.startswith("segunda"):
        return Colegiado.SEGUNDA_CAMARA
    return None


def _ano(texto: str) -> int:
    ano = int(texto)
    if ano < 100:
        ano += 2000 if ano <= 50 else 1900
    return ano


def extrair_citacoes(texto: str) -> list[RefAcordao]:
    """Na ordem do texto, sem repetir. Ignora o negrito e o itálico do markdown."""
    texto = re.sub(r"[*_]", "", texto)
    vistas: dict[RefAcordao, None] = {}
    for lista in _LISTA.finditer(texto):
        for item in _ITEM_RE.finditer(lista.group(0)):
            ref = RefAcordao(
                numero=int(item["numero"].replace(".", "")),
                ano=_ano(item["ano"]),
                colegiado=normalizar_colegiado(item["colegiado"]),
            )
            vistas.setdefault(ref, None)
    return list(vistas)


def mesma_decisao(citada: RefAcordao, gabarito: RefAcordao) -> bool:
    """Número e ano batem e os dois têm o mesmo colegiado. Sem colegiado, não conta."""
    return (
        citada.numero == gabarito.numero
        and citada.ano == gabarito.ano
        and citada.colegiado is not None
        and citada.colegiado == gabarito.colegiado
    )
