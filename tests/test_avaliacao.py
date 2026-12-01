import pytest

from tcu_pactum.evaluation.abstencao import eh_abstencao, taxas
from tcu_pactum.evaluation.citacao import avaliar_citacoes
from tcu_pactum.evaluation.recuperacao import (
    acordaos_ranqueados,
    hit_at_k,
    recall_at_k,
    reciprocal_rank,
    resumir,
)
from tcu_pactum.generation.prompts import FRASE_ABSTENCAO, montar_mensagens
from tcu_pactum.schema import Candidato, Colegiado, RefAcordao, TipoPergunta

P = Colegiado.PLENARIO
A, B, C, D = (RefAcordao(numero=n, ano=2024, colegiado=P) for n in (1, 2, 3, 4))


def test_metricas_de_recuperacao():
    ranking = [C, A, D, B]
    assert recall_at_k(ranking, [A, B], 2) == 0.5
    assert recall_at_k(ranking, [A, B], 4) == 1.0
    assert hit_at_k(ranking, [A, B], 1) == 0.0
    assert hit_at_k(ranking, [A, B], 2) == 1.0
    assert reciprocal_rank(ranking, [A, B]) == 0.5
    assert reciprocal_rank(ranking, [RefAcordao(numero=9, ano=2024, colegiado=P)]) == 0.0
    with pytest.raises(ValueError):
        recall_at_k(ranking, [], 5)


def test_chunks_do_mesmo_acordao_contam_uma_vez(chunks):
    candidatos = [Candidato(chunk=c, score=0) for c in chunks]
    duplicados = [candidatos[0], candidatos[1], candidatos[0]]
    assert acordaos_ranqueados(duplicados) == [chunks[0].ref]


def test_resumir():
    r = resumir([[A, B], [C, A]], [[A], [A]], ks=(1,))
    assert r == {"mrr": 0.75, "recall@1": 0.5, "hit@1": 0.5}


def test_avaliar_citacoes():
    resposta = (
        "Conforme o Acórdão 1/2024-Plenário e o Acórdão 3/2024-Plenário, é irregular. "
        "Ver também o Acórdão 99/2024-Plenário e o Acórdão 2/2024."
    )
    corpus = {A, B, C, D}
    av = avaliar_citacoes(resposta, gabarito=[A, B], contexto={A, B}, corpus=corpus)
    assert av.corretas == 1
    assert av.precisao == pytest.approx(1 / 4)
    assert av.revocacao == 0.5
    assert av.ambiguas == 1
    assert av.fora_do_contexto == 2
    assert av.inexistentes == 1


def test_resposta_sem_citacao():
    av = avaliar_citacoes("Não há resposta.", gabarito=[A], contexto={A})
    assert av.precisao is None and av.revocacao == 0.0 and av.inexistentes is None


@pytest.mark.parametrize(
    "resposta",
    [
        FRASE_ABSTENCAO,
        "Nao encontrei nos trechos fundamento suficiente para responder.",
        "Os trechos recuperados não tratam dessa questão.",
        "Não é possível responder com base no contexto.",
    ],
)
def test_detecta_abstencao(resposta):
    assert eh_abstencao(resposta)


def test_nao_confunde_resposta_com_abstencao():
    assert not eh_abstencao("Não é cabível a exigência, conforme o Acórdão 1/2024-Plenário.")


def test_taxas_de_abstencao():
    respostas = [FRASE_ABSTENCAO, "Resposta com Acórdão 1/2024-Plenário.", FRASE_ABSTENCAO]
    tipos = [TipoPergunta.FORA_DE_ESCOPO, TipoPergunta.FORA_DE_ESCOPO, TipoPergunta.BUSCA_DIRETA]
    assert taxas(respostas, tipos) == {"abstencao_correta": 0.5, "abstencao_indevida": 1.0}


def test_prompt_inclui_contexto_numerado(chunks):
    mensagens = montar_mensagens("Pergunta?", [Candidato(chunk=c, score=1) for c in chunks[:2]])
    assert mensagens[0]["role"] == "system" and FRASE_ABSTENCAO in mensagens[0]["content"]
    assert "[1] Acórdão 1234/2022-Plenário" in mensagens[1]["content"]
    assert mensagens[1]["content"].endswith("PERGUNTA: Pergunta?")
