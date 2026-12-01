from __future__ import annotations

from typing import Protocol

from tcu_pactum.schema import Candidato, Filtros


class Buscador(Protocol):
    """Busca. Filtra antes de ordenar: filtrar o top-k depois deixa a lista pela metade."""

    nome: str

    def buscar(self, consulta: str, k: int, filtros: Filtros | None = None) -> list[Candidato]: ...
