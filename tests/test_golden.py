import json
from datetime import date

import pytest

from tcu_pactum.generation.prompts import FRASE_ABSTENCAO
from tcu_pactum.golden import Tarefa, gerar_item, mensagens, para_item, selecionar
from tcu_pactum.schema import Colegiado, Enunciado, RefAcordao, Regime, TipoPergunta


def _enunciado(key, numero, ano, texto="É irregular exigir X.", area="Licitação",
               subtema="Atestado", data=None):
    return Enunciado(
        key=key,
        ref=RefAcordao(numero=numero, ano=ano, colegiado=Colegiado.PLENARIO),
        enunciado=texto,
        area=area,
        tema="Qualificação técnica",
        subtema=subtema,
        data_sessao=data or date(ano, 6, 1),
    )


@pytest.fixture
def base():
    enunciados = [
        _enunciado("E1", 10, 2021),
        _enunciado("E2", 20, 2025),
        _enunciado("E3", 30, 2023, texto="Admite-se Y."),
        _enunciado("E4", 40, 2022, subtema="Prazo"),
        _enunciado("E5", 50, 2024, subtema="Prazo"),
        _enunciado("E6", 60, 2019, area="Pessoal", subtema="Aposentadoria"),
    ]
    regimes = {
        "10/2021-Plenário": Regime.LEI_8666,
        "20/2025-Plenário": Regime.LEI_14133,
        "30/2023-Plenário": Regime.AMBOS,
        "40/2022-Plenário": Regime.NENHUM,
        "50/2024-Plenário": Regime.NENHUM,
    }
    return enunciados, regimes


def test_selecionar_monta_cada_variante(base):
    enunciados, regimes = base
    metas = dict.fromkeys(
        ["evolucao", "multi_hop", "premissa_falsa", "busca_direta", "sem_respaldo"], 1
    )
    tarefas = {t.variante: t for t in selecionar(enunciados, regimes, metas)}

    antigo, novo = tarefas["evolucao"].enunciados
    assert (antigo.key, novo.key) == ("E1", "E2")
    assert {e.key for e in tarefas["multi_hop"].enunciados} == {"E4", "E5"}
    assert tarefas["sem_respaldo"].enunciados[0].key == "E6"
    assert tarefas["busca_direta"].enunciados[0].key == "E3"
    assert "premissa_falsa" not in tarefas
    assert len({t.id for t in tarefas.values()}) == len(tarefas)


def test_selecionar_e_estavel(base):
    enunciados, regimes = base
    assert selecionar(enunciados, regimes, semente=7) == selecionar(enunciados, regimes, semente=7)


def test_para_item_busca_direta(base):
    enunciados, _ = base
    tarefa = Tarefa("busca_direta-001", "busca_direta", (enunciados[2],))
    item = para_item(tarefa, json.dumps({"pergunta": "Pode Y?", "resposta": "Sim."}))
    assert item.tipo == TipoPergunta.BUSCA_DIRETA
    assert [r.chave for r in item.acordaos_suporte] == ["30/2023-Plenário"]
    assert item.enunciado_origem == "E3"
    assert "Acórdão 30/2023-Plenário" in mensagens(tarefa)[1]["content"]


def test_para_item_rejeita_pergunta_com_citacao(base):
    enunciados, _ = base
    tarefa = Tarefa("busca_direta-001", "busca_direta", (enunciados[0],))
    with pytest.raises(ValueError, match="cita"):
        para_item(tarefa, json.dumps({"pergunta": "O Acórdão 10/2021-Plenário vale?",
                                      "resposta": "Sim."}))


def test_sem_respaldo_vira_abstencao(base):
    enunciados, _ = base
    tarefa = Tarefa("sem_respaldo-001", "sem_respaldo", (enunciados[5],))
    item = para_item(tarefa, json.dumps({"pergunta": "Como conta tempo rural?", "resposta": ""}))
    assert item.tipo == TipoPergunta.FORA_DE_ESCOPO
    assert item.resposta_referencia == FRASE_ABSTENCAO
    assert item.acordaos_suporte == []


def test_gerar_item_tenta_de_novo(base):
    enunciados, _ = base
    tarefa = Tarefa("busca_direta-001", "busca_direta", (enunciados[2],))
    saidas = iter(["não é json", json.dumps({"pergunta": "Pode Y?", "resposta": "Sim."})])
    assert gerar_item(tarefa, lambda _: next(saidas)).pergunta == "Pode Y?"
    with pytest.raises(RuntimeError, match="busca_direta-001"):
        gerar_item(tarefa, lambda _: "{}", tentativas=2)
