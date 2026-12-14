import pytest

from tcu_pactum.config import ModeloConfig
from tcu_pactum.generation.cliente import OllamaGerador, criar


def test_ollama_manda_num_ctx_e_registra_tokens():
    visto = {}

    def enviar(url, corpo):
        visto["url"] = url
        visto["corpo"] = corpo
        return {
            "message": {"content": "  Acórdão 1/2024-Plenário.  "},
            "prompt_eval_count": 12,
            "eval_count": 5,
            "total_duration": 1_500_000_000,
        }

    gerador = OllamaGerador("qwen3:14b", num_ctx=16384, enviar=enviar)
    resposta = gerador.gerar([{"role": "user", "content": "oi"}])

    assert visto["url"] == "http://127.0.0.1:11434/api/chat"
    assert visto["corpo"]["stream"] is False
    assert visto["corpo"]["think"] is False
    assert visto["corpo"]["options"]["num_ctx"] == 16384
    assert visto["corpo"]["options"]["num_predict"] == 1024
    assert resposta.texto == "Acórdão 1/2024-Plenário."
    assert resposta.tokens_entrada == 12
    assert resposta.tokens_saida == 5
    assert resposta.latencia_s == pytest.approx(1.5)
    assert resposta.custo_usd == 0


def test_ollama_sem_texto_falha():
    gerador = OllamaGerador("qwen3:14b", num_ctx=4096, enviar=lambda url, corpo: {"message": {}})
    with pytest.raises(RuntimeError, match="não devolveu texto"):
        gerador.gerar([{"role": "user", "content": "oi"}])


def test_criar_so_aceita_ollama():
    local = criar(ModeloConfig(provedor="ollama", modelo="qwen3:14b", num_ctx=8192))
    assert local.num_ctx == 8192
    with pytest.raises(ValueError, match="openai"):
        criar(ModeloConfig(provedor="openai", modelo="gpt-5.2"))
