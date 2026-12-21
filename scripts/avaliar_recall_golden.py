"""Recall@K por acórdão no golden_v0, filtrado por nível (ouro ou prata).

Rota de produção do estágio 1: híbrida (BM25 + BGE-M3, RRF), 50 candidatos,
reranker e 30 chunks, que é o que o gerador recebe. Mede também a mesma busca
sem o reranker e com 50 chunks, para comparação. Perguntas sem acórdão de
suporte (sem_respaldo) ficam de fora: não há gabarito de busca.

Uso, na raiz:
    .venv/Scripts/python.exe scripts/avaliar_recall_golden.py --nivel ouro
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from datetime import date
from pathlib import Path

from tcu_pactum.config import carregar
from tcu_pactum.corpus import ler_jsonl
from tcu_pactum.evaluation.recuperacao import acordaos_ranqueados, resumir
from tcu_pactum.pipeline import carregar_buscador, filtros_da_consulta
from tcu_pactum.retrieval.hibrida import BuscadorComRerank
from tcu_pactum.schema import ItemGolden, RefAcordao

RAIZ = Path(__file__).resolve().parents[1]
GOLDEN = RAIZ / "data" / "golden" / "golden_v0.jsonl"
KS = (1, 5, 10, 20, 30)
PROFUNDIDADE = 50


def posicao(ranking: list[RefAcordao], ref: RefAcordao) -> int | None:
    try:
        return ranking.index(ref) + 1
    except ValueError:
        return None


def familia(item: ItemGolden) -> str:
    """Tipo do par; em fora de escopo, separa premissa falsa pelo prefixo do id."""
    if item.id.startswith("premissa_falsa"):
        return "premissa_falsa"
    return item.tipo


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--nivel", choices=["ouro", "prata"], default="ouro")
    args = ap.parse_args()

    cfg = carregar(RAIZ / "configs" / "exemplo_estagio1.yaml")
    k_prod = cfg.recuperacao.k
    todos = [x for x in ler_jsonl(GOLDEN, ItemGolden) if x.nivel == args.nivel]
    itens = [x for x in todos if x.acordaos_suporte]
    fora = [x.id for x in todos if not x.acordaos_suporte]
    print(
        f"nivel={args.nivel} pares={len(todos)} com_gabarito={len(itens)} "
        f"sem_gabarito={len(fora)} k_producao={k_prod}",
        flush=True,
    )

    buscador = carregar_buscador(cfg, RAIZ)
    if not isinstance(buscador, BuscadorComRerank):
        raise SystemExit("o índice do estágio 1 não está com reranker")

    rotas: dict[str, list[list[RefAcordao]]] = {"producao": [], "sem_rerank": [], "rerank_50": []}
    detalhes = []
    for n, item in enumerate(itens, start=1):
        filtros = filtros_da_consulta(cfg.recuperacao, item.pergunta)
        rr = buscador.buscar(item.pergunta, PROFUNDIDADE, filtros)
        base = buscador.base.buscar(item.pergunta, PROFUNDIDADE, filtros)
        prod = acordaos_ranqueados(rr[:k_prod])
        rotas["producao"].append(prod)
        rotas["rerank_50"].append(acordaos_ranqueados(rr))
        sem = acordaos_ranqueados(base[:k_prod])
        rotas["sem_rerank"].append(sem)
        gab = [
            {
                "chave": ref.chave,
                "producao": posicao(prod, ref),
                "sem_rerank": posicao(sem, ref),
                "rerank_50": posicao(rotas["rerank_50"][-1], ref),
            }
            for ref in item.acordaos_suporte
        ]
        detalhes.append(
            {
                "id": item.id,
                "tipo": familia(item),
                "acordaos_unicos_producao": len(prod),
                "gabarito": gab,
            }
        )
        pos = " ".join(f"{g['chave']}={g['producao'] or 'fora'}" for g in gab)
        print(f"{n:>3}/{len(itens)} {item.id} {pos}", flush=True)

    gabaritos = [x.acordaos_suporte for x in itens]
    metricas = {nome: resumir(r, gabaritos, KS) for nome, r in rotas.items()}

    por_tipo: dict[str, dict] = {}
    grupos: dict[str, list[int]] = defaultdict(list)
    for i, item in enumerate(itens):
        grupos[familia(item)].append(i)
    for tipo, idx in sorted(grupos.items()):
        por_tipo[tipo] = {
            "n": len(idx),
            **resumir(
                [rotas["producao"][i] for i in idx],
                [gabaritos[i] for i in idx],
                KS,
            ),
        }

    perdidos = [
        {"id": d["id"], "tipo": d["tipo"], "chave": g["chave"], "rerank_50": g["rerank_50"]}
        for d in detalhes
        for g in d["gabarito"]
        if g["producao"] is None
    ]
    saida = {
        "data": date.today().isoformat(),
        "golden": "data/golden/golden_v0.jsonl",
        "nivel": args.nivel,
        "pares": len(todos),
        "n": len(itens),
        "sem_gabarito": fora,
        "indice": cfg.nome,
        "ks": list(KS),
        "producao": {
            "variante": cfg.recuperacao.variante,
            "k_chunks": k_prod,
            "k_candidatos": cfg.recuperacao.k_candidatos,
            "reranker": cfg.recuperacao.reranker,
        },
        "metricas": metricas,
        "por_tipo_producao": por_tipo,
        "fora_dos_30": perdidos,
        "itens": detalhes,
        "nota": (
            "Métrica no acórdão: vários chunks do mesmo acórdão contam uma vez. "
            "producao = híbrida + reranker, 30 chunks (o que o gerador recebe). "
            "sem_rerank = mesma híbrida sem o reranker, 30 chunks. "
            "rerank_50 = híbrida + reranker, 50 chunks. "
            "K conta acórdãos distintos, então Recall@30 pode ficar abaixo do teto "
            "quando 30 chunks trazem menos de 30 acórdãos."
        ),
    }
    destino = RAIZ / "data" / "avaliacao" / f"recall_golden_v0_{args.nivel}.json"
    destino.write_text(json.dumps(saida, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for nome, m in metricas.items():
        resumo = " ".join(f"{k}={v:.3f}" for k, v in m.items())
        print(f"{nome.upper():<10} {resumo}", flush=True)
    print(f"escreveu {destino}", flush=True)


if __name__ == "__main__":
    main()
