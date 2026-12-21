"""YAML do experimento. Reclama antes de rodar se faltar campo ou se o nome estiver errado."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, model_validator

from tcu_pactum.schema import Filtros


class _Base(BaseModel):
    model_config = ConfigDict(extra="forbid")


class ChunkingConfig(_Base):
    estrategia: Literal["fixo", "estrutural", "semantico"] = "estrutural"
    tamanho: int = 400
    sobreposicao: int = 50
    percentil: float = 95
    embedding_semantico: str | None = None
    cabecalho: bool = True


class FiltrosConfig(_Base):
    fixos: Filtros = Field(default_factory=Filtros)
    extrair_da_pergunta: bool = False


class RecuperacaoConfig(_Base):
    variante: Literal["bm25", "densa", "hibrida", "hibrida_rerank"] = "hibrida_rerank"
    k: int = 10
    k_candidatos: int = 50
    k_rrf: int = 60
    embedding: str | None = "BAAI/bge-m3"
    reranker: str | None = "BAAI/bge-reranker-v2-m3"
    filtros: FiltrosConfig = Field(default_factory=FiltrosConfig)

    @model_validator(mode="after")
    def _coerente(self) -> RecuperacaoConfig:
        if self.variante != "bm25" and not self.embedding:
            raise ValueError(f"a variante {self.variante} exige `embedding`")
        if self.variante == "hibrida_rerank" and not self.reranker:
            raise ValueError("a variante hibrida_rerank exige `reranker`")
        return self


class ModeloConfig(_Base):
    provedor: Literal["ollama", "openai", "anthropic", "google", "maritaca"]
    modelo: str
    """Tag do Ollama ou id da API. Travar antes da rodada."""
    temperatura: float = 0.0
    max_tokens: int = 1024
    num_ctx: int | None = None
    """Ollama. Sem isso ele corta o contexto no padrão, que é curto."""
    esforco: Literal["none", "low", "medium", "high"] | None = None
    """OpenAI: reasoning_effort. Vazio é none, o que a geração usa."""

    @model_validator(mode="after")
    def _num_ctx_local(self) -> ModeloConfig:
        if self.provedor == "ollama" and not self.num_ctx:
            raise ValueError(f"{self.modelo}: defina num_ctx; o padrão do Ollama trunca o contexto")
        return self


class AvaliacaoConfig(_Base):
    ks: list[int] = Field(default_factory=lambda: [1, 3, 5, 10, 20])
    juiz: ModeloConfig | None = None
    prompts_ragas: Path | None = Path("configs/prompts_ragas_pt")


class ExperimentoConfig(_Base):
    nome: str
    estagio: Literal[1, 2]
    semente: int = 42
    corpus: Path
    golden: Path
    chunking: ChunkingConfig = Field(default_factory=ChunkingConfig)
    recuperacao: RecuperacaoConfig = Field(default_factory=RecuperacaoConfig)
    geradores: list[ModeloConfig] = Field(default_factory=list)
    avaliacao: AvaliacaoConfig = Field(default_factory=AvaliacaoConfig)
    saida: Path = Path("results")

    @model_validator(mode="after")
    def _estagio(self) -> ExperimentoConfig:
        if self.estagio == 2 and not self.geradores:
            raise ValueError("o estágio 2 precisa de pelo menos um gerador")
        return self


def carregar(caminho: Path | str) -> ExperimentoConfig:
    with Path(caminho).open(encoding="utf-8") as f:
        return ExperimentoConfig.model_validate(yaml.safe_load(f))
