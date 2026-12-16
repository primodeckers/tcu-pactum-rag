"""Recall@K do piloto: busca atual contra expansão (partes + paráfrase) fundida por RRF.

Não mexe no Golden e não chama gerador de resposta. A paráfrase é uma linha
do Gemma local, só para a busca.
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

from tcu_pactum.config import carregar
from tcu_pactum.corpus import ler_jsonl
from tcu_pactum.evaluation.recuperacao import acordaos_ranqueados, resumir
from tcu_pactum.pipeline import carregar_buscador, filtros_da_consulta
from tcu_pactum.retrieval.expansao import buscar_expandido, expandir
from tcu_pactum.retrieval.hibrida import BuscadorComRerank, reranquear
from tcu_pactum.schema import ItemGolden, RefAcordao

KS = (1, 5, 10, 20, 30)
PROFUNDIDADE = 50
POOL_RERANK = 30
ALVOS = {"multi_hop-002", "multi_hop-004"}
MODELO_PARAFRASE = "gemma2:9b"


def _ollama(corpo: dict, timeout: int = 180) -> dict:
    req = urllib.request.Request(
        "http://127.0.0.1:11434/api/chat",
        data=json.dumps(corpo).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def parafrase(pergunta: str) -> str | None:
    try:
        msg = _ollama(
            {
                "model": MODELO_PARAFRASE,
                "stream": False,
                "keep_alive": "10m",
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "Reescreva a pergunta numa única linha de busca, "
                            "com os termos jurídicos centrais. Sem aspas e sem comentário."
                        ),
                    },
                    {"role": "user", "content": pergunta},
                ],
                "options": {"temperature": 0, "num_predict": 80},
            }
        )
    except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError) as exc:
        print(f"parafrase indisponivel: {exc}", flush=True)
        return None
    texto = msg.get("message", {}).get("content", "").strip().splitlines()
    if not texto:
        return None
    linha = texto[0].strip(" \"'`")
    if len(linha) < 20 or linha.casefold() == pergunta.casefold():
        return None
    return linha


def descarregar_parafrase() -> None:
    try:
        urllib.request.urlopen(
            urllib.request.Request(
                "http://127.0.0.1:11434/api/generate",
                data=json.dumps({"model": MODELO_PARAFRASE, "keep_alive": 0}).encode(),
                headers={"Content-Type": "application/json"},
            ),
            timeout=30,
        )
    except (urllib.error.URLError, TimeoutError):
        pass


def posicao(ranking: list[RefAcordao], ref: RefAcordao) -> str:
    try:
        return str(ranking.index(ref) + 1)
    except ValueError:
        return "fora"


def main() -> None:
    cfg = carregar("configs/exemplo_estagio1.yaml")
    itens = list(ler_jsonl(cfg.golden, ItemGolden))
    print(f"itens={len(itens)} profundidade={PROFUNDIDADE}", flush=True)
    extras: dict[str, list[str]] = {}
    for item in itens:
        linha = parafrase(item.pergunta)
        extras[item.id] = [linha] if linha else []
        partes = expandir(item.pergunta)
        print(
            f"VAR {item.id} partes={len(partes)} parafrase={linha or '-'}",
            flush=True,
        )
    descarregar_parafrase()

    buscador = carregar_buscador(cfg)
    if not isinstance(buscador, BuscadorComRerank):
        raise SystemExit("o índice do estágio 1 não está com reranker")
    reranker = buscador.reranker
    base_rank: list[list[RefAcordao]] = []
    exp_rank: list[list[RefAcordao]] = []
    rr_rank: list[list[RefAcordao]] = []
    gabaritos = []
    for item in itens:
        filtros = filtros_da_consulta(cfg.recuperacao, item.pergunta)
        base = acordaos_ranqueados(buscador.buscar(item.pergunta, PROFUNDIDADE, filtros))
        exp_chunks = buscar_expandido(
            buscador,
            item.pergunta,
            PROFUNDIDADE,
            filtros,
            extras=extras[item.id],
        )
        exp = acordaos_ranqueados(exp_chunks)
        rr = acordaos_ranqueados(
            reranquear(
                reranker,
                item.pergunta,
                exp_chunks,
                PROFUNDIDADE,
                origem="expansao+rerank",
                pool=POOL_RERANK,
            )
        )
        base_rank.append(base)
        exp_rank.append(exp)
        rr_rank.append(rr)
        gabaritos.append(item.acordaos_suporte)
        if item.id in ALVOS:
            print(f"ITEM {item.id}", flush=True)
            for ref in item.acordaos_suporte:
                no_pool = any(c.chunk.ref == ref for c in exp_chunks[:POOL_RERANK])
                print(
                    f"  {ref.chave} base={posicao(base, ref)} exp={posicao(exp, ref)} "
                    f"rerank={posicao(rr, ref)} no_top{POOL_RERANK}={no_pool}",
                    flush=True,
                )
            print(f"  unicos base={len(base)} exp={len(exp)} rerank={len(rr)}", flush=True)

    base_m = resumir(base_rank, gabaritos, KS)
    exp_m = resumir(exp_rank, gabaritos, KS)
    rr_m = resumir(rr_rank, gabaritos, KS)
    print("BASE " + json.dumps(base_m, ensure_ascii=False), flush=True)
    print("EXP  " + json.dumps(exp_m, ensure_ascii=False), flush=True)
    print("RR   " + json.dumps(rr_m, ensure_ascii=False), flush=True)
    alvos = []
    for item, base, exp, rr in zip(itens, base_rank, exp_rank, rr_rank, strict=True):
        if item.id not in ALVOS:
            continue
        alvos.append(
            {
                "id": item.id,
                "gabarito": [
                    {
                        "chave": ref.chave,
                        "base": posicao(base, ref),
                        "exp": posicao(exp, ref),
                        "rerank": posicao(rr, ref),
                    }
                    for ref in item.acordaos_suporte
                ],
            }
        )
    saida = {
        "data": "2026-12-15",
        "n": len(itens),
        "golden": str(cfg.golden),
        "indice": cfg.nome,
        "profundidade_chunks": PROFUNDIDADE,
        "ks": list(KS),
        "baseline_declarada": {"recall@10": 0.6, "hit@10": 0.7},
        "baseline": base_m,
        "expansao": exp_m,
        "rerank": rr_m,
        "reranker": cfg.recuperacao.reranker,
        "pool_rerank": POOL_RERANK,
        "multi_hop": alvos,
        "nota": (
            "Baseline: pergunta inteira, híbrida com rerank, top 50 chunks. "
            "Expansão: partes coordenadas e uma paráfrase do gemma2:9b, "
            "cada uma rerankeada e fundida por RRF. "
            "Rerank: o cross-encoder reordena os 30 chunks do topo fundido "
            "contra a pergunta original. Métrica no acórdão."
        ),
    }
    destino = Path("data/avaliacao/recall_piloto_v0.json")
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("w", encoding="utf-8") as f:
        json.dump(saida, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"escreveu {destino}", flush=True)


def medir_producao() -> None:
    """Confirma o Recall da rota de produção: um passe do reranker, k do YAML."""
    cfg = carregar("configs/exemplo_estagio1.yaml")
    itens = list(ler_jsonl(cfg.golden, ItemGolden))
    k = cfg.recuperacao.k
    print(f"producao variante={cfg.recuperacao.variante} k={k} itens={len(itens)}", flush=True)
    buscador = carregar_buscador(cfg)
    ranks: list[list[RefAcordao]] = []
    gabaritos = []
    detalhes = []
    for item in itens:
        filtros = filtros_da_consulta(cfg.recuperacao, item.pergunta)
        ranking = acordaos_ranqueados(buscador.buscar(item.pergunta, k, filtros))
        ranks.append(ranking)
        gabaritos.append(item.acordaos_suporte)
        if item.id in ALVOS:
            print(f"ITEM {item.id} unicos={len(ranking)}", flush=True)
            for ref in item.acordaos_suporte:
                print(f"  {ref.chave} pos={posicao(ranking, ref)}", flush=True)
            detalhes.append(
                {
                    "id": item.id,
                    "gabarito": [
                        {"chave": ref.chave, "pos": posicao(ranking, ref)}
                        for ref in item.acordaos_suporte
                    ],
                }
            )
    metricas = resumir(ranks, gabaritos, KS)
    print("PROD " + json.dumps(metricas, ensure_ascii=False), flush=True)
    destino = Path("data/avaliacao/recall_piloto_v0.json")
    anterior = json.loads(destino.read_text(encoding="utf-8")) if destino.exists() else {}
    anterior["producao"] = {
        "variante": cfg.recuperacao.variante,
        "k": k,
        "k_candidatos": cfg.recuperacao.k_candidatos,
        "reranker": cfg.recuperacao.reranker,
        "expansao": False,
        "segundo_passe": False,
        "metricas": metricas,
        "multi_hop": detalhes,
    }
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(anterior, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"escreveu {destino}", flush=True)


if __name__ == "__main__":
    if "--producao" in sys.argv:
        medir_producao()
    else:
        main()
