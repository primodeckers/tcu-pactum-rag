from pathlib import Path

import pytest
from pydantic import ValidationError

from tcu_pactum.config import ExperimentoConfig, carregar
from tcu_pactum.schema import Secao

CONFIGS = Path(__file__).parents[1] / "configs"


@pytest.mark.parametrize("arquivo", sorted(CONFIGS.glob("*.yaml")))
def test_exemplos_validam(arquivo):
    carregar(arquivo)


def test_filtros_fixos_do_exemplo():
    cfg = carregar(CONFIGS / "exemplo_estagio1.yaml")
    assert cfg.recuperacao.filtros.fixos.secoes == {Secao.VOTO, Secao.ACORDAO}


def _base(**extra):
    return {"nome": "x", "estagio": 1, "corpus": "c", "golden": "g", **extra}


def test_ollama_sem_num_ctx_falha():
    with pytest.raises(ValidationError, match="num_ctx"):
        ExperimentoConfig.model_validate(
            _base(estagio=2, geradores=[{"provedor": "ollama", "modelo": "qwen3:14b"}])
        )


def test_campo_desconhecido_falha():
    with pytest.raises(ValidationError):
        ExperimentoConfig.model_validate(_base(recuperacao={"varaiante": "bm25"}))


def test_estagio2_exige_gerador():
    with pytest.raises(ValidationError, match="gerador"):
        ExperimentoConfig.model_validate(_base(estagio=2))
