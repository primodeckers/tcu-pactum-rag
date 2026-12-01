import pytest

ragas = pytest.importorskip("ragas")

from ragas.metrics.collections.faithfulness.util import (  # noqa: E402
    NLIStatementPrompt,
    StatementGeneratorPrompt,
)

from tcu_pactum.evaluation import ragas_pt  # noqa: E402


class MetricaFalsa:
    def __init__(self):
        self.statement_generator_prompt = StatementGeneratorPrompt()
        self.nli_statement_prompt = NLIStatementPrompt()


def test_salvar_e_carregar_preserva_prompt(tmp_path):
    original = MetricaFalsa()
    original.statement_generator_prompt.instruction = "Decomponha a resposta em afirmações."
    original.statement_generator_prompt.language = "portuguese"
    ragas_pt.salvar(original, "faithfulness", tmp_path)

    nova = MetricaFalsa()
    ragas_pt.carregar(nova, "faithfulness", tmp_path)
    for atributo in ragas_pt.PROMPTS_POR_METRICA["faithfulness"]:
        a, b = getattr(original, atributo), getattr(nova, atributo)
        assert ragas_pt.prompt_para_dict(a) == ragas_pt.prompt_para_dict(b)
    assert nova.statement_generator_prompt.language == "portuguese"


def test_carregar_sem_arquivo_falha(tmp_path):
    with pytest.raises(FileNotFoundError, match="adaptar"):
        ragas_pt.carregar(MetricaFalsa(), "faithfulness", tmp_path)


def test_abstencao_nao_e_avaliada():
    import asyncio

    from tcu_pactum.generation.prompts import FRASE_ABSTENCAO

    resultado = asyncio.run(ragas_pt.avaliar({}, "p", FRASE_ABSTENCAO, ["c"], "ref"))
    assert resultado == {"faithfulness": None, "factual_correctness": None}
