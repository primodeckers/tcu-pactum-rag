"""Cliente do Ollama na máquina local. Custo zero; registra tokens e latência."""

from __future__ import annotations

import json
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass

from tcu_pactum.config import ModeloConfig

Enviar = Callable[[str, dict], dict]


@dataclass(frozen=True)
class RespostaGerada:
    texto: str
    tokens_entrada: int
    tokens_saida: int
    latencia_s: float
    custo_usd: float = 0.0


def post_json(url: str, corpo: dict) -> dict:
    pedido = urllib.request.Request(
        url,
        data=json.dumps(corpo).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(pedido, timeout=600) as resposta:
        return json.load(resposta)


class OllamaGerador:
    def __init__(
        self,
        modelo: str,
        num_ctx: int,
        temperatura: float = 0.0,
        max_tokens: int = 1024,
        host: str = "http://127.0.0.1:11434",
        enviar: Enviar = post_json,
    ):
        if num_ctx <= 0:
            raise ValueError("num_ctx precisa ser positivo")
        self.modelo = modelo
        self.num_ctx = num_ctx
        self.temperatura = temperatura
        self.max_tokens = max_tokens
        self.host = host.rstrip("/")
        self.enviar = enviar

    def gerar(self, mensagens: list[dict[str, str]]) -> RespostaGerada:
        corpo = {
            "model": self.modelo,
            "messages": mensagens,
            "stream": False,
            "think": False,
            "options": {
                "temperature": self.temperatura,
                "num_ctx": self.num_ctx,
                "num_predict": self.max_tokens,
            },
        }
        dados = self.enviar(f"{self.host}/api/chat", corpo)
        texto = (dados.get("message") or {}).get("content")
        if not texto:
            raise RuntimeError(f"Ollama não devolveu texto para {self.modelo}")
        return RespostaGerada(
            texto=texto.strip(),
            tokens_entrada=int(dados.get("prompt_eval_count") or 0),
            tokens_saida=int(dados.get("eval_count") or 0),
            latencia_s=int(dados.get("total_duration") or 0) / 1_000_000_000,
            custo_usd=0.0,
        )


def criar(modelo: ModeloConfig) -> OllamaGerador:
    if modelo.provedor != "ollama":
        raise ValueError(f"provedor {modelo.provedor} ainda não tem cliente")
    return OllamaGerador(
        modelo.modelo,
        num_ctx=modelo.num_ctx or 0,
        temperatura=modelo.temperatura,
        max_tokens=modelo.max_tokens,
    )
