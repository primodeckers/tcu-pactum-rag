"""Pergunta, busca, resposta e conferência das citações. O script e a API usam este serviço."""

from __future__ import annotations

import time
from collections.abc import Iterator
from datetime import date
from typing import Any, Protocol

from pydantic import BaseModel

from tcu_pactum.citacoes import extrair_citacoes, mesma_decisao
from tcu_pactum.config import RecuperacaoConfig
from tcu_pactum.evaluation.abstencao import eh_abstencao
from tcu_pactum.generation.cliente import PedacoGerado, RespostaGerada
from tcu_pactum.generation.prompts import FRASE_ABSTENCAO, montar_mensagens
from tcu_pactum.pipeline import filtros_da_consulta
from tcu_pactum.retrieval.base import Buscador
from tcu_pactum.retrieval.filtros_consulta import combinar
from tcu_pactum.schema import Filtros, Regime, Secao


class Gerador(Protocol):
    modelo: str

    def gerar(self, mensagens: list[dict[str, str]]) -> RespostaGerada: ...


class Trecho(BaseModel):
    acordao: str
    secao: Secao
    data_sessao: date
    relator: str
    regime: Regime
    texto: str
    score: float


class Citacao(BaseModel):
    acordao: str
    no_contexto: bool
    """Falso quando o modelo citou acórdão que a busca não trouxe, ou citou sem colegiado."""


class Resposta(BaseModel):
    pergunta: str
    resposta: str
    abstencao: bool
    citacoes: list[Citacao]
    trechos: list[Trecho]
    filtros: Filtros
    provedor: str
    modelo: str
    tokens_entrada: int
    tokens_saida: int
    tokens_por_segundo: float
    n_trechos: int
    segundos_busca: float
    segundos_geracao: float
    segundos_total: float


def _stream_do_gerador(gerador: Gerador, mensagens: list[dict[str, str]]) -> Iterator[PedacoGerado]:
    """Usa `gerar_stream` se existir; senão emite o resultado de `gerar` de uma vez."""
    stream = getattr(gerador, "gerar_stream", None)
    if callable(stream):
        yield from stream(mensagens)
        return
    gerada = gerador.gerar(mensagens)
    yield PedacoGerado(delta=gerada.texto)
    yield PedacoGerado(
        pronto=True,
        tokens_entrada=gerada.tokens_entrada,
        tokens_saida=gerada.tokens_saida,
        latencia_s=gerada.latencia_s,
    )


class Assistente:
    def __init__(
        self,
        cfg: RecuperacaoConfig,
        buscador: Buscador,
        gerador: Gerador,
        k: int | None = None,
        provedor: str = "ollama",
    ) -> None:
        self.cfg = cfg
        self.buscador = buscador
        self.gerador = gerador
        self.provedor = provedor
        self.k = k or cfg.k
        self._geradores: dict[tuple[str, str], Gerador] = {(provedor, gerador.modelo): gerador}

    def _gerador(self, provedor: str | None, modelo: str | None) -> tuple[str, Gerador]:
        p = (provedor or self.provedor).strip()
        m = (modelo or self.gerador.modelo).strip()
        chave = (p, m)
        if chave not in self._geradores:
            from tcu_pactum.config import ModeloConfig
            from tcu_pactum.generation.cliente import criar

            kwargs: dict = {"provedor": p, "modelo": m}
            if p == "ollama":
                # gemma2:9b fica em 8k para caber na 4090 junto do Qwen; demais tags 16k.
                kwargs["num_ctx"] = 8192 if m == "gemma2:9b" else 16384
            self._geradores[chave] = criar(ModeloConfig.model_validate(kwargs))
        return p, self._geradores[chave]

    def _montar_trechos(self, candidatos) -> list[Trecho]:
        return [
            Trecho(
                acordao=str(c.chunk.ref),
                secao=c.chunk.secao,
                data_sessao=c.chunk.data_sessao,
                relator=c.chunk.relator,
                regime=c.chunk.regime,
                texto=c.chunk.texto,
                score=c.score,
            )
            for c in candidatos
        ]

    def _resposta_final(
        self,
        *,
        pergunta: str,
        texto: str,
        trechos: list[Trecho],
        filtros: Filtros,
        provedor: str,
        modelo: str,
        segundos_busca: float,
        tokens_entrada: int,
        tokens_saida: int,
        segundos_geracao: float,
        refs: list,
    ) -> Resposta:
        citacoes = [
            Citacao(acordao=str(r), no_contexto=any(mesma_decisao(r, ref) for ref in refs))
            for r in extrair_citacoes(texto)
        ]
        tps = (
            tokens_saida / segundos_geracao
            if segundos_geracao > 0 and tokens_saida > 0
            else 0.0
        )
        return Resposta(
            pergunta=pergunta,
            resposta=texto,
            abstencao=eh_abstencao(texto),
            citacoes=citacoes,
            trechos=trechos,
            filtros=filtros,
            provedor=provedor,
            modelo=modelo,
            tokens_entrada=tokens_entrada,
            tokens_saida=tokens_saida,
            tokens_por_segundo=round(tps, 1),
            n_trechos=len(trechos),
            segundos_busca=segundos_busca,
            segundos_geracao=segundos_geracao,
            segundos_total=round(segundos_busca + segundos_geracao, 3),
        )

    def responder(
        self,
        pergunta: str,
        filtros_tela: Filtros | None = None,
        provedor: str | None = None,
        modelo: str | None = None,
    ) -> Resposta:
        for evento in self.responder_stream(pergunta, filtros_tela, provedor, modelo):
            if evento["tipo"] == "final":
                return evento["resposta"]
            if evento["tipo"] == "erro":
                raise RuntimeError(evento["mensagem"])
        raise RuntimeError("stream encerrou sem resposta final")

    def responder_stream(
        self,
        pergunta: str,
        filtros_tela: Filtros | None = None,
        provedor: str | None = None,
        modelo: str | None = None,
    ) -> Iterator[dict[str, Any]]:
        """Gera eventos: inicio → (busca) → [trechos + delta]* → progresso* → final | erro.

        Os trechos só são emitidos junto com o primeiro token (ou com a abstenção),
        para a UI não pintar o acordeão segundos antes da resposta começar.
        """
        provedor_usado, gerador = self._gerador(provedor, modelo)
        yield {
            "tipo": "inicio",
            "provedor": provedor_usado,
            "modelo": gerador.modelo,
            "pergunta": pergunta,
        }

        filtros = combinar(filtros_da_consulta(self.cfg, pergunta), filtros_tela)
        inicio = time.perf_counter()
        candidatos = self.buscador.buscar(pergunta, self.k, filtros)
        segundos_busca = time.perf_counter() - inicio
        trechos = self._montar_trechos(candidatos)
        evento_trechos = {
            "tipo": "trechos",
            "trechos": [t.model_dump(mode="json") for t in trechos],
            "filtros": filtros.model_dump(mode="json"),
            "n_trechos": len(trechos),
            "segundos_busca": segundos_busca,
        }

        if not candidatos:
            yield evento_trechos
            final = self._resposta_final(
                pergunta=pergunta,
                texto=FRASE_ABSTENCAO,
                trechos=trechos,
                filtros=filtros,
                provedor=provedor_usado,
                modelo=gerador.modelo,
                segundos_busca=segundos_busca,
                tokens_entrada=0,
                tokens_saida=0,
                segundos_geracao=0.0,
                refs=[],
            )
            yield {"tipo": "final", "resposta": final}
            return

        mensagens = montar_mensagens(pergunta, candidatos)
        texto = ""
        inicio_geracao = time.perf_counter()
        tokens_in = tokens_out = 0
        latencia = 0.0
        trechos_enviados = False
        try:
            for pedaco in _stream_do_gerador(gerador, mensagens):
                if pedaco.delta:
                    # Sincroniza: trechos imediatamente antes do primeiro pedaço de texto.
                    if not trechos_enviados:
                        yield evento_trechos
                        trechos_enviados = True
                    texto += pedaco.delta
                    yield {"tipo": "delta", "texto": pedaco.delta}
                    decorrido = time.perf_counter() - inicio_geracao
                    # Estimativa parcial até o chunk final com contagens reais.
                    estimado = max(1, len(texto.split()))
                    yield {
                        "tipo": "progresso",
                        "segundos_busca": segundos_busca,
                        "segundos_geracao": round(decorrido, 3),
                        "segundos_total": round(segundos_busca + decorrido, 3),
                        "tokens_entrada": tokens_in,
                        "tokens_saida": estimado,
                        "tokens_por_segundo": round(estimado / decorrido, 1) if decorrido > 0 else 0.0,
                        "n_trechos": len(trechos),
                        "provedor": provedor_usado,
                        "modelo": gerador.modelo,
                    }
                if pedaco.pronto:
                    tokens_in = pedaco.tokens_entrada
                    tokens_out = pedaco.tokens_saida
                    latencia = pedaco.latencia_s
        except Exception as e:
            if not trechos_enviados:
                yield evento_trechos
            yield {"tipo": "erro", "mensagem": str(e)}
            return

        if not texto.strip():
            if not trechos_enviados:
                yield evento_trechos
            yield {"tipo": "erro", "mensagem": f"{gerador.modelo} não devolveu texto"}
            return

        refs = [c.chunk.ref for c in candidatos]
        final = self._resposta_final(
            pergunta=pergunta,
            texto=texto.strip(),
            trechos=trechos,
            filtros=filtros,
            provedor=provedor_usado,
            modelo=gerador.modelo,
            segundos_busca=segundos_busca,
            tokens_entrada=tokens_in,
            tokens_saida=tokens_out,
            segundos_geracao=latencia if latencia > 0 else time.perf_counter() - inicio_geracao,
            refs=refs,
        )
        yield {"tipo": "final", "resposta": final}
