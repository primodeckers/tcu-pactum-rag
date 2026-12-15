import json

from fastapi.testclient import TestClient

from tcu_pactum.assistente.api import criar_app
from tcu_pactum.assistente.servico import Assistente
from tcu_pactum.config import RecuperacaoConfig
from tcu_pactum.generation.cliente import RespostaGerada
from tcu_pactum.generation.prompts import FRASE_ABSTENCAO
from tcu_pactum.retrieval.bm25 import BuscadorBM25
from tcu_pactum.schema import Colegiado


class GeradorFixo:
    modelo = "falso"

    def __init__(self, texto: str) -> None:
        self.texto = texto
        self.mensagens = None

    def gerar(self, mensagens):
        self.mensagens = mensagens
        return RespostaGerada(self.texto, tokens_entrada=10, tokens_saida=5, latencia_s=0.5)


def _assistente(chunks, texto):
    cfg = RecuperacaoConfig(variante="bm25", k=2, filtros={"extrair_da_pergunta": True})
    return Assistente(cfg, BuscadorBM25(chunks), GeradorFixo(texto))


def _eventos_sse(texto: str) -> list[dict]:
    eventos = []
    for bloco in texto.split("\n\n"):
        for linha in bloco.split("\n"):
            linha = linha.strip()
            if linha.startswith("data:"):
                eventos.append(json.loads(linha[5:].strip()))
    return eventos


def _resposta_final_sse(cliente: TestClient, **json_corpo) -> dict:
    r = cliente.post("/api/perguntar", json=json_corpo)
    assert r.status_code == 200
    assert "text/event-stream" in r.headers.get("content-type", "")
    eventos = _eventos_sse(r.text)
    finais = [e for e in eventos if e.get("tipo") == "final"]
    assert finais, f"sem evento final: {eventos!r}"
    return finais[-1]["resposta"]


def test_confere_citacoes_contra_o_contexto(chunks):
    texto = ("Conforme o Acórdão 89/2023-2ª Câmara, a prorrogação exige pesquisa de preços. "
             "Ver também o Acórdão 999/2020-Plenário.")
    r = _assistente(chunks, texto).responder("prorrogação de contrato de serviço contínuo")
    assert r.trechos[0].acordao == "Acórdão 89/2023-Segunda Câmara"
    assert [(c.acordao, c.no_contexto) for c in r.citacoes] == [
        ("Acórdão 89/2023-Segunda Câmara", True),
        ("Acórdão 999/2020-Plenário", False),
    ]
    assert not r.abstencao
    assert r.tokens_entrada == 10


def test_filtro_da_pergunta_e_da_tela(chunks):
    assistente = _assistente(chunks, "x")
    r = assistente.responder("atestados no Plenário a partir de 2024")
    assert {t.acordao for t in r.trechos} == {"Acórdão 567/2024-Plenário"}
    assert r.filtros.colegiados == {Colegiado.PLENARIO}


def test_sem_trecho_abstem_sem_chamar_o_modelo(chunks):
    assistente = _assistente(chunks, "não devia ser chamado")
    r = assistente.responder("prescrição da pretensão punitiva em 2019")
    assert r.trechos == []
    assert r.abstencao and r.resposta == FRASE_ABSTENCAO
    assert assistente.gerador.mensagens is None


def test_api(chunks):
    app = criar_app(lambda: _assistente(chunks, FRASE_ABSTENCAO))
    with TestClient(app) as cliente:
        assert cliente.get("/api/saude").json() == {"pronto": True, "modelo": "falso"}
        corpo = {"pergunta": "reajuste do contrato", "filtros": {"colegiados": ["Primeira Câmara"]}}
        dados = _resposta_final_sse(cliente, **corpo)
        assert dados["abstencao"] is True
        assert dados["provedor"] == "ollama"
        assert dados["modelo"] == "falso"
        assert {t["acordao"] for t in dados["trechos"]} == {"Acórdão 2001/2025-Primeira Câmara"}
        assert cliente.post("/api/perguntar", json={"pergunta": ""}).status_code == 422


def test_stream_trechos_junto_com_primeiro_delta(chunks):
    """Trechos não podem sair antes do primeiro token — senão a UI desenha o acordeão cedo."""
    eventos = list(
        _assistente(chunks, "Resposta curta.").responder_stream(
            "prorrogação de contrato de serviço contínuo"
        )
    )
    tipos = [e["tipo"] for e in eventos]
    assert "trechos" in tipos and "delta" in tipos
    assert tipos.index("trechos") == tipos.index("delta") - 1
    assert tipos.index("inicio") < tipos.index("trechos")
    assert tipos.index("delta") < tipos.index("final")


def test_api_eco_provedor_modelo_do_corpo(chunks, monkeypatch):
    """O rodapé precisa do provedor/modelo efetivos daquela consulta."""
    criado: list[tuple[str, str]] = []

    class GeradorEco:
        def __init__(self, modelo: str) -> None:
            self.modelo = modelo

        def gerar(self, mensagens):
            return RespostaGerada("ok", tokens_entrada=1, tokens_saida=1, latencia_s=0.1)

    def fake_criar(cfg):
        criado.append((cfg.provedor, cfg.modelo))
        return GeradorEco(cfg.modelo)

    monkeypatch.setattr("tcu_pactum.generation.cliente.criar", fake_criar)
    app = criar_app(lambda: _assistente(chunks, "base"))
    with TestClient(app) as cliente:
        dados = _resposta_final_sse(
            cliente,
            pergunta="reequilíbrio econômico-financeiro",
            provedor="openai",
            modelo="gpt-5.2",
        )
    assert dados["provedor"] == "openai"
    assert dados["modelo"] == "gpt-5.2"
    assert criado == [("openai", "gpt-5.2")]
