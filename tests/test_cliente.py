import pytest

from tcu_pactum.config import ModeloConfig
from tcu_pactum.generation.cliente import (
    AnthropicGerador,
    ChatCompletionsGerador,
    OllamaGerador,
    criar,
)


def test_ollama_manda_num_ctx_e_registra_tokens():
    visto = {}

    def enviar(url, corpo, headers):
        visto["url"] = url
        visto["corpo"] = corpo
        visto["headers"] = headers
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
    assert visto["corpo"]["keep_alive"] == "30m"
    assert visto["corpo"]["options"]["num_ctx"] == 16384
    assert visto["corpo"]["options"]["num_predict"] == 1024
    assert resposta.texto == "Acórdão 1/2024-Plenário."
    assert resposta.tokens_entrada == 12
    assert resposta.tokens_saida == 5
    assert resposta.latencia_s == pytest.approx(1.5)
    assert resposta.custo_usd == 0
    assert "format" not in visto["corpo"]

    gerador.gerar([{"role": "user", "content": "oi"}], formato_json=True)
    assert visto["corpo"]["format"] == "json"


def test_ollama_sem_texto_falha():
    gerador = OllamaGerador(
        "qwen3:14b", num_ctx=4096, enviar=lambda url, corpo, headers: {"message": {}}
    )
    with pytest.raises(RuntimeError, match="não devolveu texto"):
        gerador.gerar([{"role": "user", "content": "oi"}])


def test_chat_completions_openai_e_maritaca():
    visto = {}

    def enviar(url, corpo, headers):
        visto["url"] = url
        visto["corpo"] = corpo
        visto["headers"] = headers
        return {
            "choices": [{"message": {"content": "  ok  "}}],
            "usage": {"prompt_tokens": 9, "completion_tokens": 2},
        }

    gerador = ChatCompletionsGerador(
        "gpt-5.2",
        api_key="sk-teste",
        base_url="https://api.openai.com/v1",
        enviar=enviar,
    )
    r = gerador.gerar([{"role": "user", "content": "oi"}])
    assert visto["url"] == "https://api.openai.com/v1/chat/completions"
    assert visto["headers"]["Authorization"] == "Bearer sk-teste"
    assert visto["corpo"]["model"] == "gpt-5.2"
    assert visto["corpo"]["max_completion_tokens"] == 1024
    assert "max_tokens" not in visto["corpo"]
    assert visto["corpo"]["reasoning_effort"] == "none"
    assert "temperature" not in visto["corpo"]
    assert r.texto == "ok"
    assert r.tokens_entrada == 9
    assert r.tokens_saida == 2

    gerador.gerar([{"role": "user", "content": "oi"}], formato_json=True)
    assert visto["corpo"]["response_format"] == {"type": "json_object"}

    juiz = ChatCompletionsGerador(
        "gpt-6.3-astra",
        api_key="sk-teste",
        base_url="https://api.openai.com/v1",
        enviar=enviar,
        esforco="low",
    )
    juiz.gerar([{"role": "user", "content": "oi"}])
    assert visto["corpo"]["reasoning_effort"] == "low"

    maritaca = ChatCompletionsGerador(
        "sabia-4",
        api_key="mk-teste",
        base_url="https://chat.maritaca.ai/api",
        enviar=enviar,
    )
    maritaca.gerar([{"role": "user", "content": "oi"}])
    assert visto["url"] == "https://chat.maritaca.ai/api/chat/completions"
    assert visto["headers"]["Authorization"] == "Bearer mk-teste"
    assert visto["corpo"]["max_tokens"] == 1024
    assert "max_completion_tokens" not in visto["corpo"]
    assert visto["corpo"]["temperature"] == 0.0


def test_anthropic_messages():
    visto = {}

    def enviar(url, corpo, headers):
        visto["url"] = url
        visto["corpo"] = corpo
        visto["headers"] = headers
        return {
            "content": [{"type": "text", "text": "  Claude ok  "}],
            "usage": {"input_tokens": 11, "output_tokens": 3},
        }

    gerador = AnthropicGerador("claude-opus-4-5", api_key="ant-teste", enviar=enviar)
    r = gerador.gerar(
        [
            {"role": "system", "content": "seja breve"},
            {"role": "user", "content": "oi"},
        ]
    )
    assert visto["url"] == "https://api.anthropic.com/v1/messages"
    assert visto["headers"]["x-api-key"] == "ant-teste"
    assert visto["headers"]["anthropic-version"] == "2023-06-01"
    assert visto["corpo"]["system"] == "seja breve"
    assert visto["corpo"]["messages"] == [{"role": "user", "content": "oi"}]
    assert r.texto == "Claude ok"
    assert r.tokens_entrada == 11
    assert r.tokens_saida == 3


def test_criar_despacha_provedores(monkeypatch):
    local = criar(ModeloConfig(provedor="ollama", modelo="qwen3:14b", num_ctx=8192))
    assert isinstance(local, OllamaGerador)
    assert local.num_ctx == 8192

    gemma2 = criar(ModeloConfig(provedor="ollama", modelo="gemma2:9b", num_ctx=8192))
    assert isinstance(gemma2, OllamaGerador)
    assert gemma2.modelo == "gemma2:9b"
    assert gemma2.num_ctx == 8192

    monkeypatch.setenv("OPENAI_API_KEY", "sk-x")
    openai = criar(ModeloConfig(provedor="openai", modelo="gpt-5.2"))
    assert isinstance(openai, ChatCompletionsGerador)
    assert openai.base_url == "https://api.openai.com/v1"

    monkeypatch.setenv("MARITACA_API_KEY", "mk-x")
    maritaca = criar(ModeloConfig(provedor="maritaca", modelo="sabia-4"))
    assert isinstance(maritaca, ChatCompletionsGerador)
    assert maritaca.base_url == "https://chat.maritaca.ai/api"

    monkeypatch.setenv("ANTHROPIC_API_KEY", "ant-x")
    claude = criar(ModeloConfig(provedor="anthropic", modelo="claude-opus-4-5"))
    assert isinstance(claude, AnthropicGerador)

    with pytest.raises(ValueError, match="ainda não tem cliente"):
        criar(ModeloConfig(provedor="google", modelo="gemini-pro"))


def test_criar_exige_chave(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(ValueError, match="OPENAI_API_KEY"):
        criar(ModeloConfig(provedor="openai", modelo="gpt-5.2"))
