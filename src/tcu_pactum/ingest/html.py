"""Tira o HTML das colunas de texto e devolve parágrafos."""

from __future__ import annotations

import re
from html.parser import HTMLParser

_BLOCOS = {"p", "div", "li", "tr", "br", "h1", "h2", "h3", "h4", "h5", "h6", "table"}
_IGNORAR = {"script", "style"}
_ESPACOS = re.compile(r"\s+")


class _Coletor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.paragrafos: list[str] = []
        self._atual: list[str] = []
        self._ignorando = 0

    def _fechar(self) -> None:
        texto = _ESPACOS.sub(" ", "".join(self._atual)).strip()
        if texto:
            self.paragrafos.append(texto)
        self._atual = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in _IGNORAR:
            self._ignorando += 1
        elif tag in _BLOCOS:
            self._fechar()

    def handle_endtag(self, tag: str) -> None:
        if tag in _IGNORAR:
            self._ignorando = max(0, self._ignorando - 1)
        elif tag in _BLOCOS:
            self._fechar()

    def handle_data(self, data: str) -> None:
        if not self._ignorando:
            self._atual.append(data)


def html_para_paragrafos(html: str | None) -> list[str]:
    if not html:
        return []
    coletor = _Coletor()
    coletor.feed(html)
    coletor.close()
    coletor._fechar()
    return coletor.paragrafos
