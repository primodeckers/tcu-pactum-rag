"""API do assistente. Sobe com `uvicorn tcu_pactum.assistente.api:app` na raiz do repositório.

Variáveis: TCU_CONFIG (YAML da busca), TCU_PROVEDOR (ollama|openai|maritaca|anthropic),
TCU_MODELO, TCU_NUM_CTX (só Ollama). Chaves: OPENAI_API_KEY, MARITACA_API_KEY,
ANTHROPIC_API_KEY. O índice carrega uma vez na subida.

`/api/perguntar` responde em Server-Sent Events (text/event-stream):
inicio → (busca) → trechos+delta* → progresso* → final | erro.
Trechos só saem junto com o primeiro token (ou com a abstenção).
"""

from __future__ import annotations

import json
import os
from collections.abc import Callable, Iterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel, Field

from tcu_pactum.assistente.servico import Assistente, Resposta
from tcu_pactum.schema import Filtros

WEB = Path(__file__).parents[3] / "web" / "dist"


class Pergunta(BaseModel):
    pergunta: str = Field(min_length=3, max_length=2000)
    filtros: Filtros | None = None
    provedor: str | None = Field(default=None, pattern="^(ollama|openai|maritaca|anthropic)$")
    modelo: str | None = Field(default=None, min_length=1, max_length=80)


def carregar_do_ambiente() -> Assistente:
    from tcu_pactum.config import ModeloConfig, carregar
    from tcu_pactum.env import carregar_dotenv
    from tcu_pactum.generation.cliente import criar
    from tcu_pactum.pipeline import carregar_buscador

    carregar_dotenv()
    cfg = carregar(os.environ.get("TCU_CONFIG", "configs/exemplo_estagio1.yaml"))
    provedor = os.environ.get("TCU_PROVEDOR", "ollama")
    permitidos = {"ollama", "openai", "maritaca", "anthropic"}
    if provedor not in permitidos:
        raise ValueError(f"TCU_PROVEDOR inválido: {provedor}; use {sorted(permitidos)}")
    modelo = os.environ.get("TCU_MODELO", "qwen3:14b")
    num_ctx = int(os.environ["TCU_NUM_CTX"]) if "TCU_NUM_CTX" in os.environ else None
    if provedor == "ollama" and num_ctx is None:
        num_ctx = 16384
    gerador = criar(
        ModeloConfig.model_validate(
            {"provedor": provedor, "modelo": modelo, "num_ctx": num_ctx}
        )
    )
    return Assistente(cfg.recuperacao, carregar_buscador(cfg), gerador, provedor=provedor)


def _serializar_evento(evento: dict) -> dict:
    saida = dict(evento)
    resp = saida.get("resposta")
    if isinstance(resp, Resposta):
        saida["resposta"] = resp.model_dump(mode="json")
    return saida


def _sse(evento: dict) -> str:
    return f"data: {json.dumps(_serializar_evento(evento), ensure_ascii=False)}\n\n"


def criar_app(fabrica: Callable[[], Assistente] = carregar_do_ambiente) -> FastAPI:
    estado: dict[str, Assistente] = {}

    @asynccontextmanager
    async def ciclo(_: FastAPI):
        estado["assistente"] = fabrica()
        yield

    app = FastAPI(title="TCU-Pactum-RAG", lifespan=ciclo)

    @app.get("/api/saude")
    def saude() -> dict:
        assistente = estado.get("assistente")
        return {"pronto": assistente is not None,
                "modelo": assistente.gerador.modelo if assistente else None}

    @app.post("/api/perguntar")
    def perguntar(corpo: Pergunta) -> StreamingResponse:
        assistente = estado.get("assistente")
        if assistente is None:
            raise HTTPException(503, "o índice ainda está carregando")

        def gerar() -> Iterator[str]:
            try:
                for evento in assistente.responder_stream(
                    corpo.pergunta.strip(),
                    corpo.filtros,
                    provedor=corpo.provedor,
                    modelo=corpo.modelo,
                ):
                    yield _sse(evento)
            except ValueError as e:
                yield _sse({"tipo": "erro", "mensagem": str(e)})
            except Exception as e:
                yield _sse({"tipo": "erro", "mensagem": str(e)})

        return StreamingResponse(
            gerar(),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no",
            },
        )

    if WEB.exists():
        indice = WEB / "index.html"

        @app.get("/{caminho:path}")
        def spa(caminho: str) -> FileResponse:
            """Serve arquivos estáticos; rotas SPA (/dashboard) caem no index.html."""
            if caminho.startswith("api/"):
                raise HTTPException(404, "não encontrado")
            alvo = (WEB / caminho).resolve()
            try:
                alvo.relative_to(WEB.resolve())
            except ValueError as e:
                raise HTTPException(404, "não encontrado") from e
            if caminho and alvo.is_file():
                return FileResponse(alvo)
            if not indice.is_file():
                raise HTTPException(404, "frontend não buildado")
            return FileResponse(indice)

    return app


app = criar_app()
