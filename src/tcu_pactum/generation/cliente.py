"""Clientes de LLM: Ollama local e APIs OpenAI-compatíveis (OpenAI, Maritaca) + Anthropic.

Ollama (`OllamaGerador`) aceita qualquer tag local — no benchmark: `qwen3:14b`
e `gemma2:9b` (ver `configs/exemplo_estagio2.yaml`; Gemma 2 usa `num_ctx=8192`).
OpenAI/Maritaca usam Chat Completions; Anthropic usa Messages.

Chaves só por variável de ambiente — nunca hardcoded.
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from typing import Protocol

from tcu_pactum.config import ModeloConfig

Enviar = Callable[[str, dict, dict[str, str]], dict]

# (variável de chave, base_url padrão)
_PROVEDORES_CHAT = {
    "openai": ("OPENAI_API_KEY", "https://api.openai.com/v1"),
    "maritaca": ("MARITACA_API_KEY", "https://chat.maritaca.ai/api"),
}


@dataclass(frozen=True)
class RespostaGerada:
    texto: str
    tokens_entrada: int
    tokens_saida: int
    latencia_s: float
    custo_usd: float = 0.0


@dataclass(frozen=True)
class PedacoGerado:
    """Um pedaço do stream: `delta` é texto novo; com `pronto` vêm os totais."""

    delta: str = ""
    pronto: bool = False
    tokens_entrada: int = 0
    tokens_saida: int = 0
    latencia_s: float = 0.0


class GeradorLLM(Protocol):
    modelo: str

    def gerar(
        self, mensagens: list[dict[str, str]], formato_json: bool = False
    ) -> RespostaGerada: ...


def post_json(url: str, corpo: dict, headers: dict[str, str] | None = None) -> dict:
    cabecalhos = {"Content-Type": "application/json"}
    if headers:
        cabecalhos.update(headers)
    pedido = urllib.request.Request(
        url,
        data=json.dumps(corpo).encode(),
        headers=cabecalhos,
        method="POST",
    )
    try:
        with urllib.request.urlopen(pedido, timeout=600) as resposta:
            return json.load(resposta)
    except urllib.error.HTTPError as e:
        detalhe = e.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"HTTP {e.code} em {url}: {detalhe}") from e


def _abrir_post(url: str, corpo: dict, headers: dict[str, str] | None = None):
    cabecalhos = {"Content-Type": "application/json"}
    if headers:
        cabecalhos.update(headers)
    pedido = urllib.request.Request(
        url,
        data=json.dumps(corpo).encode(),
        headers=cabecalhos,
        method="POST",
    )
    try:
        return urllib.request.urlopen(pedido, timeout=600)
    except urllib.error.HTTPError as e:
        detalhe = e.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"HTTP {e.code} em {url}: {detalhe}") from e


def _iter_linhas_json(resposta) -> Iterator[dict]:
    for bruto in resposta:
        linha = bruto.decode("utf-8", errors="replace").strip()
        if linha:
            yield json.loads(linha)


def _iter_sse_json(resposta) -> Iterator[dict]:
    """Linhas `data: {...}` do Chat Completions em stream; ignora `[DONE]`."""
    for bruto in resposta:
        linha = bruto.decode("utf-8", errors="replace").strip()
        if not linha or linha.startswith(":"):
            continue
        if not linha.startswith("data:"):
            continue
        dados = linha[5:].strip()
        if not dados or dados == "[DONE]":
            break
        yield json.loads(dados)


def _chave(nome_env: str, *alternativas: str) -> str:
    for nome in (nome_env, *alternativas):
        valor = os.environ.get(nome, "").strip()
        if valor:
            return valor
    nomes = ", ".join((nome_env, *alternativas))
    raise ValueError(f"defina a chave de API em uma destas variáveis: {nomes}")


class OllamaGerador:
    def __init__(
        self,
        modelo: str,
        num_ctx: int,
        temperatura: float = 0.0,
        max_tokens: int = 1024,
        host: str = "http://127.0.0.1:11434",
        enviar: Enviar | None = None,
        keep_alive: str = "30m",
    ):
        if num_ctx <= 0:
            raise ValueError("num_ctx precisa ser positivo")
        self.modelo = modelo
        self.num_ctx = num_ctx
        self.temperatura = temperatura
        self.max_tokens = max_tokens
        self.host = host.rstrip("/")
        self.keep_alive = keep_alive
        self.enviar = enviar or (lambda url, corpo, headers: post_json(url, corpo, headers))

    def _corpo_chat(self, mensagens: list[dict[str, str]], *, stream: bool, formato_json: bool) -> dict:
        corpo = {
            "model": self.modelo,
            "messages": mensagens,
            "stream": stream,
            "think": False,
            "keep_alive": self.keep_alive,
            "options": {
                "temperature": self.temperatura,
                "num_ctx": self.num_ctx,
                "num_predict": self.max_tokens,
            },
        }
        if formato_json:
            corpo["format"] = "json"
        return corpo

    def gerar(self, mensagens: list[dict[str, str]], formato_json: bool = False) -> RespostaGerada:
        # keep_alive evita descarregar o modelo entre consultas seguidas no mesmo tag.
        inicio = time.perf_counter()
        dados = self.enviar(
            f"{self.host}/api/chat",
            self._corpo_chat(mensagens, stream=False, formato_json=formato_json),
            {},
        )
        latencia = time.perf_counter() - inicio
        texto = (dados.get("message") or {}).get("content")
        if not texto:
            raise RuntimeError(f"Ollama não devolveu texto para {self.modelo}")
        duracao = int(dados.get("total_duration") or 0) / 1_000_000_000
        return RespostaGerada(
            texto=texto.strip(),
            tokens_entrada=int(dados.get("prompt_eval_count") or 0),
            tokens_saida=int(dados.get("eval_count") or 0),
            latencia_s=duracao if duracao > 0 else latencia,
            custo_usd=0.0,
        )

    def gerar_stream(
        self, mensagens: list[dict[str, str]], formato_json: bool = False
    ) -> Iterator[PedacoGerado]:
        inicio = time.perf_counter()
        texto = ""
        with _abrir_post(
            f"{self.host}/api/chat",
            self._corpo_chat(mensagens, stream=True, formato_json=formato_json),
            {},
        ) as resp:
            for dados in _iter_linhas_json(resp):
                trecho = ((dados.get("message") or {}).get("content")) or ""
                if trecho:
                    texto += trecho
                    yield PedacoGerado(delta=trecho)
                if dados.get("done"):
                    latencia = time.perf_counter() - inicio
                    duracao = int(dados.get("total_duration") or 0) / 1_000_000_000
                    if not texto.strip():
                        raise RuntimeError(f"Ollama não devolveu texto para {self.modelo}")
                    yield PedacoGerado(
                        pronto=True,
                        tokens_entrada=int(dados.get("prompt_eval_count") or 0),
                        tokens_saida=int(dados.get("eval_count") or 0),
                        latencia_s=duracao if duracao > 0 else latencia,
                    )
                    return
        raise RuntimeError(f"Ollama encerrou o stream sem done para {self.modelo}")


class ChatCompletionsGerador:
    """OpenAI Chat Completions — serve OpenAI e Maritaca (Sabiá).

    OpenAI (gpt-5+) rejeita `max_tokens` e exige `max_completion_tokens`.
    Maritaca e outros compatíveis ainda usam `max_tokens`.
    """

    def __init__(
        self,
        modelo: str,
        api_key: str,
        base_url: str,
        temperatura: float = 0.0,
        max_tokens: int = 1024,
        enviar: Enviar | None = None,
        *,
        campo_limite: str | None = None,
        esforco: str = "none",
    ):
        if not api_key:
            raise ValueError("api_key não pode ser vazia")
        self.modelo = modelo
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.temperatura = temperatura
        self.max_tokens = max_tokens
        self.esforco = esforco
        self.enviar = enviar or (lambda url, corpo, headers: post_json(url, corpo, headers))
        if campo_limite:
            self.campo_limite = campo_limite
        elif "api.openai.com" in self.base_url:
            self.campo_limite = "max_completion_tokens"
        else:
            self.campo_limite = "max_tokens"
        # Maritaca: o stream SSE demora/engole o TTFB; volta ao caminho sem stream.
        self._stream_nativo = "maritaca.ai" not in self.base_url

    def _corpo_chat(self, mensagens: list[dict[str, str]], *, stream: bool, formato_json: bool) -> dict:
        corpo: dict = {
            "model": self.modelo,
            "messages": mensagens,
            "stream": stream,
            self.campo_limite: self.max_tokens,
        }
        # gpt-5.x só aceita temperature com reasoning_effort=none; Maritaca ok.
        # O juiz pode pedir esforço maior (low, medium, high); a geração fica em none.
        if self.campo_limite == "max_completion_tokens":
            corpo["reasoning_effort"] = self.esforco
        else:
            corpo["temperature"] = self.temperatura
        if formato_json:
            corpo["response_format"] = {"type": "json_object"}
        if stream and self._stream_nativo:
            # usage no último chunk (OpenAI); Maritaca não usa este caminho.
            corpo["stream_options"] = {"include_usage": True}
        return corpo

    def gerar(self, mensagens: list[dict[str, str]], formato_json: bool = False) -> RespostaGerada:
        inicio = time.perf_counter()
        dados = self.enviar(
            f"{self.base_url}/chat/completions",
            self._corpo_chat(mensagens, stream=False, formato_json=formato_json),
            {"Authorization": f"Bearer {self.api_key}"},
        )
        latencia = time.perf_counter() - inicio
        escolhas = dados.get("choices") or []
        if not escolhas:
            raise RuntimeError(f"{self.modelo} não devolveu choices")
        texto = ((escolhas[0].get("message") or {}).get("content")) or ""
        if not texto:
            raise RuntimeError(f"{self.modelo} não devolveu texto")
        uso = dados.get("usage") or {}
        return RespostaGerada(
            texto=texto.strip(),
            tokens_entrada=int(uso.get("prompt_tokens") or 0),
            tokens_saida=int(uso.get("completion_tokens") or 0),
            latencia_s=latencia,
            custo_usd=0.0,
        )

    def gerar_stream(
        self, mensagens: list[dict[str, str]], formato_json: bool = False
    ) -> Iterator[PedacoGerado]:
        # Maritaca: stream nativo demora dezenas de segundos no 1º byte; usa `gerar`.
        if not self._stream_nativo:
            gerada = self.gerar(mensagens, formato_json=formato_json)
            yield PedacoGerado(delta=gerada.texto)
            yield PedacoGerado(
                pronto=True,
                tokens_entrada=gerada.tokens_entrada,
                tokens_saida=gerada.tokens_saida,
                latencia_s=gerada.latencia_s,
            )
            return

        inicio = time.perf_counter()
        texto = ""
        tokens_in = tokens_out = 0
        with _abrir_post(
            f"{self.base_url}/chat/completions",
            self._corpo_chat(mensagens, stream=True, formato_json=formato_json),
            {"Authorization": f"Bearer {self.api_key}"},
        ) as resp:
            for dados in _iter_sse_json(resp):
                uso = dados.get("usage") or {}
                if uso:
                    tokens_in = int(uso.get("prompt_tokens") or tokens_in)
                    tokens_out = int(uso.get("completion_tokens") or tokens_out)
                escolhas = dados.get("choices") or []
                if not escolhas:
                    continue
                delta = ((escolhas[0].get("delta") or {}).get("content")) or ""
                if delta:
                    texto += delta
                    yield PedacoGerado(delta=delta)
        if not texto.strip():
            raise RuntimeError(f"{self.modelo} não devolveu texto")
        yield PedacoGerado(
            pronto=True,
            tokens_entrada=tokens_in,
            tokens_saida=tokens_out or max(1, len(texto.split())),
            latencia_s=time.perf_counter() - inicio,
        )


class AnthropicGerador:
    """Anthropic Messages API (Claude) — mesma interface `.gerar`."""

    def __init__(
        self,
        modelo: str,
        api_key: str,
        base_url: str = "https://api.anthropic.com",
        temperatura: float = 0.0,
        max_tokens: int = 1024,
        enviar: Enviar | None = None,
    ):
        if not api_key:
            raise ValueError("api_key não pode ser vazia")
        self.modelo = modelo
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.temperatura = temperatura
        self.max_tokens = max_tokens
        self.enviar = enviar or (lambda url, corpo, headers: post_json(url, corpo, headers))

    def gerar(self, mensagens: list[dict[str, str]], formato_json: bool = False) -> RespostaGerada:
        sistema = "\n\n".join(m["content"] for m in mensagens if m.get("role") == "system")
        chat = [m for m in mensagens if m.get("role") != "system"]
        if formato_json:
            extra = "Responda somente com JSON válido, sem markdown."
            sistema = f"{sistema}\n\n{extra}".strip() if sistema else extra
        corpo: dict = {
            "model": self.modelo,
            "messages": chat,
            "max_tokens": self.max_tokens,
            "temperature": self.temperatura,
        }
        if sistema:
            corpo["system"] = sistema
        inicio = time.perf_counter()
        dados = self.enviar(
            f"{self.base_url}/v1/messages",
            corpo,
            {
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
            },
        )
        latencia = time.perf_counter() - inicio
        blocos = dados.get("content") or []
        texto = "".join(b.get("text", "") for b in blocos if b.get("type") == "text")
        if not texto:
            raise RuntimeError(f"{self.modelo} não devolveu texto")
        uso = dados.get("usage") or {}
        return RespostaGerada(
            texto=texto.strip(),
            tokens_entrada=int(uso.get("input_tokens") or 0),
            tokens_saida=int(uso.get("output_tokens") or 0),
            latencia_s=latencia,
            custo_usd=0.0,
        )

    def gerar_stream(
        self, mensagens: list[dict[str, str]], formato_json: bool = False
    ) -> Iterator[PedacoGerado]:
        # Anthropic: um único pedaço com o texto completo (sem SSE nativo aqui).
        gerada = self.gerar(mensagens, formato_json=formato_json)
        yield PedacoGerado(delta=gerada.texto)
        yield PedacoGerado(
            pronto=True,
            tokens_entrada=gerada.tokens_entrada,
            tokens_saida=gerada.tokens_saida,
            latencia_s=gerada.latencia_s,
        )


def criar(modelo: ModeloConfig) -> GeradorLLM:
    """Despacha para Ollama, OpenAI, Maritaca ou Anthropic conforme o YAML/config."""
    from tcu_pactum.env import carregar_dotenv

    carregar_dotenv()
    if modelo.provedor == "ollama":
        return OllamaGerador(
            modelo.modelo,
            num_ctx=modelo.num_ctx or 0,
            temperatura=modelo.temperatura,
            max_tokens=modelo.max_tokens,
        )

    if modelo.provedor in _PROVEDORES_CHAT:
        env_chave, base_padrao = _PROVEDORES_CHAT[modelo.provedor]
        alts = ("MARITALK_API_KEY",) if modelo.provedor == "maritaca" else ()
        base_env = os.environ.get(f"{modelo.provedor.upper()}_BASE_URL", "").strip()
        return ChatCompletionsGerador(
            modelo.modelo,
            api_key=_chave(env_chave, *alts),
            base_url=base_env or base_padrao,
            temperatura=modelo.temperatura,
            max_tokens=modelo.max_tokens,
            esforco=modelo.esforco or "none",
        )

    if modelo.provedor == "anthropic":
        base = os.environ.get("ANTHROPIC_BASE_URL", "").strip() or "https://api.anthropic.com"
        return AnthropicGerador(
            modelo.modelo,
            api_key=_chave("ANTHROPIC_API_KEY"),
            base_url=base,
            temperatura=modelo.temperatura,
            max_tokens=modelo.max_tokens,
        )

    raise ValueError(f"provedor {modelo.provedor} ainda não tem cliente")
