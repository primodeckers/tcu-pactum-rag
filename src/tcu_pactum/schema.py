"""Tipos do pipeline."""

from __future__ import annotations

from datetime import date
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, Field


class Colegiado(StrEnum):
    PLENARIO = "Plenário"
    PRIMEIRA_CAMARA = "Primeira Câmara"
    SEGUNDA_CAMARA = "Segunda Câmara"


class Secao(StrEnum):
    SUMARIO = "Sumário"
    RELATORIO = "Relatório"
    VOTO = "Voto"
    ACORDAO = "Acórdão"
    DECLARACAO_VOTO = "Declaração de voto"


class Regime(StrEnum):
    LEI_8666 = "8.666"
    LEI_14133 = "14.133"
    AMBOS = "ambos"
    NENHUM = "nenhum"


class TipoPergunta(StrEnum):
    BUSCA_DIRETA = "busca_direta"
    MULTI_HOP = "multi_hop"
    EVOLUCAO = "evolucao"
    FORA_DE_ESCOPO = "fora_de_escopo"


class RefAcordao(BaseModel, frozen=True):
    """Número, ano e colegiado. A numeração recomeça em cada colegiado."""

    numero: int
    ano: int
    colegiado: Colegiado | None = None

    @property
    def chave(self) -> str:
        sufixo = self.colegiado.value if self.colegiado else "?"
        return f"{self.numero}/{self.ano}-{sufixo}"

    def __str__(self) -> str:
        return f"Acórdão {self.chave}"


class Acordao(BaseModel):
    ref: RefAcordao
    key: str
    data_sessao: date
    relator: str
    tipo_processo: str = ""
    assunto: str = ""
    situacao: str = ""
    autor_voto_vencedor: str = ""
    regime: Regime = Regime.NENHUM
    secoes: dict[Secao, list[str]] = Field(default_factory=dict)


class Enunciado(BaseModel):
    """Enunciado da Jurisprudência Selecionada, de onde saem as perguntas."""

    key: str
    ref: RefAcordao
    enunciado: str
    excerto: str = ""
    area: str = ""
    tema: str = ""
    subtema: str = ""
    data_sessao: date | None = None


class Chunk(BaseModel):
    id: str
    texto: str
    ref: RefAcordao
    secao: Secao
    data_sessao: date
    relator: str = ""
    regime: Regime = Regime.NENHUM
    paragrafos: tuple[int, int] | None = None

    def cabecalho(self) -> str:
        """Prefixo que entra no embedding e no BM25 junto com o texto."""
        return (
            f"{self.ref} | Sessão de {self.data_sessao:%d/%m/%Y} | "
            f"Relator: {self.relator} | Seção: {self.secao.value}"
        )

    def texto_indexavel(self) -> str:
        return f"{self.cabecalho()}\n{self.texto}"


class Filtros(BaseModel):
    """Filtro de metadados, vale para qualquer busca."""

    data_inicio: date | None = None
    data_fim: date | None = None
    colegiados: set[Colegiado] | None = None
    secoes: set[Secao] | None = None
    regimes: set[Regime] | None = None

    def vazio(self) -> bool:
        return all(v is None for v in self.model_dump().values())

    def aceita(self, chunk: Chunk) -> bool:
        if self.data_inicio and chunk.data_sessao < self.data_inicio:
            return False
        if self.data_fim and chunk.data_sessao > self.data_fim:
            return False
        if self.colegiados and chunk.ref.colegiado not in self.colegiados:
            return False
        if self.secoes and chunk.secao not in self.secoes:
            return False
        return not (self.regimes and chunk.regime not in self.regimes)


class Candidato(BaseModel):
    chunk: Chunk
    score: float
    origem: str = ""


class ItemGolden(BaseModel):
    id: str
    pergunta: str
    resposta_referencia: str
    acordaos_suporte: list[RefAcordao]
    tipo: TipoPergunta
    enunciado_origem: str | None = None
    revisado_por: list[str] = Field(default_factory=list)
    observacoes: str = ""
    # ouro: assinado por humano. prata: só o juiz Opus aceitou, sem revisão humana.
    nivel: Literal["ouro", "prata"] | None = None
