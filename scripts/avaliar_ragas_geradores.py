"""RAGAS das respostas dos 10 pares, com a busca de produção.

Sabiá, GPT, Qwen (num_ctx 32768) e Gemma 3 12B (32768): os 30 chunks de
contextos_piloto_k30.jsonl, conferidos pelo tokens_entrada gravado na geração.
Gemma 2 9B: só a cauda do contexto que coube na janela (tokens_entrada da
geração, cerca de 4 mil). A série do Gemma 2 não se compara direto com as outras.

Não chama o juiz de veredicto. O Opus entra só como juiz do RAGAS.
"""

from __future__ import annotations

import asyncio
import json
from pathlib import Path

import tiktoken

from tcu_pactum.env import carregar_dotenv
from tcu_pactum.evaluation import ragas_pt
from tcu_pactum.evaluation.abstencao import eh_abstencao
from tcu_pactum.generation.prompts import montar_mensagens
from tcu_pactum.schema import Candidato

RAIZ = Path(__file__).resolve().parents[1]
RESPOSTAS = RAIZ / "data" / "avaliacao" / "geradores_piloto_k30.jsonl"
CONTEXTOS = RAIZ / "data" / "avaliacao" / "contextos_piloto_k30.jsonl"
GOLDEN = RAIZ / "data" / "golden" / "golden_piloto_v0.jsonl"
PROMPTS = RAIZ / "configs" / "prompts_ragas_pt"
SAIDA = RAIZ / "data" / "avaliacao" / "ragas_geradores_piloto_k30.jsonl"
JUIZ = "claude-opus-4-5"
GEMMA = "gemma2:9b"
PRECO_ENTRADA = 5.0
PRECO_SAIDA = 25.0
CONTA = {"entrada": 0, "saida": 0}


def ler(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def ja_feitos() -> set[tuple[str, str]]:
    feitos = set()
    for linha in ler(SAIDA):
        if linha.get("erro"):
            continue
        feitos.add((linha["id"], linha["gerador"]))
    return feitos


def blocos(ctx: dict) -> list[str]:
    candidatos = [Candidato.model_validate(c) for c in ctx["candidatos"]]
    return [c.chunk.texto_indexavel() for c in candidatos]


_ENC = tiktoken.get_encoding("o200k_base")


def tokenizar(texto: str) -> int:
    # O Ollama desta máquina não expõe /api/tokenize. O corte usa o
    # tokenizador o200k e o tokens_entrada gravado na geração (~4 mil).
    return len(_ENC.encode(texto))


def cauda_que_coube(ctx: dict, alvo: int) -> list[str]:
    """Mantém o fim do prompt, que é o que a janela do Ollama conserva."""
    candidatos = [Candidato.model_validate(c) for c in ctx["candidatos"]]
    mensagens = montar_mensagens(ctx["pergunta"], candidatos)
    sistema = mensagens[0]["content"]
    usuario = mensagens[1]["content"]
    if tokenizar(sistema + "\n" + usuario) <= alvo:
        return blocos(ctx)
    lo, hi = 0, len(usuario)
    corte = hi
    while lo <= hi:
        meio = (lo + hi) // 2
        pedaco = usuario[meio:]
        if tokenizar(sistema + "\n" + pedaco) <= alvo:
            corte = meio
            hi = meio - 1
        else:
            lo = meio + 1
    return [usuario[corte:]]


def embrulhar(cliente):
    original = cliente.messages.create

    def create(*args, **kwargs):
        resposta = original(*args, **kwargs)
        uso = getattr(resposta, "usage", None)
        if uso is not None:
            CONTA["entrada"] += int(getattr(uso, "input_tokens", 0) or 0)
            CONTA["saida"] += int(getattr(uso, "output_tokens", 0) or 0)
        return resposta

    cliente.messages.create = create
    return cliente


def custo() -> float:
    return CONTA["entrada"] / 1_000_000 * PRECO_ENTRADA + CONTA["saida"] / 1_000_000 * PRECO_SAIDA


async def main() -> None:
    carregar_dotenv()
    from anthropic import Anthropic
    from ragas.llms import llm_factory

    juiz = llm_factory(JUIZ, provider="anthropic", client=embrulhar(Anthropic()), max_tokens=8192)
    metricas = ragas_pt.criar_metricas(juiz, PROMPTS)
    por_ctx = {c["id"]: c for c in ler(CONTEXTOS)}
    por_ref = {g["id"]: g["resposta_referencia"] for g in ler(GOLDEN)}
    respostas = [r for r in ler(RESPOSTAS) if not r.get("erro")]
    feitos = ja_feitos()
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    print(f"respostas={len(respostas)} ja={len(feitos)} pares_golden={len(por_ref)}", flush=True)

    with SAIDA.open("a", encoding="utf-8") as saida:
        for i, item in enumerate(respostas, start=1):
            chave = (item["id"], item["modelo"])
            if chave in feitos:
                print(f"pula {item['id']} {item['modelo']}", flush=True)
                continue
            ctx = por_ctx[item["id"]]
            truncado = item["modelo"] == GEMMA
            if truncado:
                vistos = cauda_que_coube(ctx, int(item.get("tokens_entrada") or 4096))
            else:
                vistos = blocos(ctx)
            referencia = por_ref.get(item["id"]) or ""
            if eh_abstencao(item["texto"]):
                notas = {"faithfulness": None, "factual_correctness": None}
                abstencao = True
            else:
                abstencao = False
                try:
                    notas = await ragas_pt.avaliar(
                        metricas,
                        ctx["pergunta"],
                        item["texto"],
                        vistos,
                        referencia,
                    )
                except Exception as erro:
                    print(f"[{i}/{len(respostas)}] {item['id']} {item['modelo']} erro {erro}", flush=True)
                    saida.write(
                        json.dumps(
                            {
                                "id": item["id"],
                                "gerador": item["modelo"],
                                "juiz": JUIZ,
                                "contexto": "truncado" if truncado else "k30",
                                "comparavel": not truncado,
                                "abstencao": False,
                                "faithfulness": None,
                                "factual_correctness": None,
                                "erro": str(erro)[:300],
                            },
                            ensure_ascii=False,
                        )
                        + "\n"
                    )
                    saida.flush()
                    continue
            registro = {
                "id": item["id"],
                "gerador": item["modelo"],
                "juiz": JUIZ,
                "contexto": "truncado" if truncado else "k30",
                "comparavel": not truncado,
                "nota": (
                    "Janela de 8.192 tokens. A entrada ficou em cerca de 4 mil tokens, "
                    "não nos 30 chunks. Esta série não se compara direto com Sabiá e GPT."
                    if truncado
                    else "30 chunks da busca de produção."
                ),
                "abstencao": abstencao,
                **notas,
            }
            saida.write(json.dumps(registro, ensure_ascii=False) + "\n")
            saida.flush()
            print(
                f"[{i}/{len(respostas)}] {item['id']} {item['modelo']} "
                f"fid={notas['faithfulness']} corr={notas['factual_correctness']} "
                f"custo_usd={custo():.4f}",
                flush=True,
            )
    print(f"arquivo={SAIDA} custo_usd={custo():.4f} tok_in={CONTA['entrada']} tok_out={CONTA['saida']}", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
