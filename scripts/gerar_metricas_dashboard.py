"""Gera web/public/metricas.json a partir dos artefatos Golden + números fixos medidos.

Uso:
  .venv\\Scripts\\python.exe scripts/gerar_metricas_dashboard.py
"""

from __future__ import annotations

import json
import statistics as st
from collections import Counter
from datetime import date
from pathlib import Path

from tcu_pactum.config import carregar

RAIZ = Path(__file__).resolve().parents[1]
GOLDEN = RAIZ / "data" / "golden"
RECALL = RAIZ / "data" / "avaliacao" / "recall_piloto_v0.json"
REVALIDACAO = RAIZ / "data" / "golden" / "piloto_juiz_revalidacao_k30.jsonl"
RAGAS = RAIZ / "data" / "avaliacao" / "ragas_candidatos_v0.jsonl"
SAIDA = RAIZ / "web" / "public" / "metricas.json"


def carregar_jsonl(caminho: Path) -> list[dict]:
    linhas: list[dict] = []
    with caminho.open(encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if linha:
                linhas.append(json.loads(linha))
    return linhas


def contagem(itens: list[dict], chave: str) -> dict[str, int]:
    return dict(Counter(str(i.get(chave) or "null") for i in itens))


def _ragas() -> list[dict] | None:
    if not RAGAS.exists():
        return None
    linhas = carregar_jsonl(RAGAS)
    if not linhas:
        return None
    por_gerador: dict[str, list[dict]] = {}
    for linha in linhas:
        por_gerador.setdefault(str(linha.get("gerador") or "desconhecido"), []).append(linha)
    saida = []
    for gerador, grupo in por_gerador.items():
        fidelidade = [float(i["faithfulness"]) for i in grupo if i.get("faithfulness") is not None]
        correcao = [
            float(i["factual_correctness"])
            for i in grupo
            if i.get("factual_correctness") is not None
        ]
        por_tipo: dict[str, list[dict]] = {}
        for item in grupo:
            tipo = str(item.get("id") or "").rsplit("-", 1)[0] or "sem_tipo"
            por_tipo.setdefault(tipo, []).append(item)
        tipos = []
        for tipo, fatia in por_tipo.items():
            fid = [float(i["faithfulness"]) for i in fatia if i.get("faithfulness") is not None]
            corr = [
                float(i["factual_correctness"])
                for i in fatia
                if i.get("factual_correctness") is not None
            ]
            tipos.append(
                {
                    "tipo": tipo,
                    "n": len(fatia),
                    "avaliados": len(fid),
                    "abstencoes": sum(1 for i in fatia if i.get("abstencao")),
                    "fidelidade": round(st.mean(fid), 3) if fid else None,
                    "correcao_factual": round(st.mean(corr), 3) if corr else None,
                }
            )
        saida.append(
            {
                "gerador": gerador,
                "n": len(grupo),
                "avaliados": len(fidelidade),
                "abstencoes": sum(1 for i in grupo if i.get("abstencao")),
                "fidelidade": round(st.mean(fidelidade), 3) if fidelidade else None,
                "correcao_factual": round(st.mean(correcao), 3) if correcao else None,
                "juiz": grupo[0].get("juiz") or "",
                "por_tipo": tipos,
            }
        )
    return saida


def _pt(valor: float) -> str:
    return f"{valor:.2f}".replace(".", ",")


def _texto_estagio1(recall: dict | None) -> str:
    if not recall:
        return "Recall@K / Hit@K / MRR ainda não rodados"
    base = recall["baseline"]
    exp = recall["expansao"]
    return (
        f"Piloto n={recall['n']}, índice {recall['indice']}. "
        f"Baseline Recall@10={_pt(base['recall@10'])} Hit@10={_pt(base['hit@10'])} "
        f"MRR={_pt(base['mrr'])}. "
        f"Expansão Recall@10={_pt(exp['recall@10'])} Hit@10={_pt(exp['hit@10'])} "
        f"MRR={_pt(exp['mrr'])}."
        + (
            ""
            if not recall.get("rerank")
            else (
                f" Rerank {recall.get('reranker', '')} no top {recall.get('pool_rerank', 30)}: "
                f"Recall@10={_pt(recall['rerank']['recall@10'])} "
                f"Hit@10={_pt(recall['rerank']['hit@10'])} "
                f"MRR={_pt(recall['rerank']['mrr'])}."
            )
        )
        + (
            ""
            if not recall.get("producao")
            else (
                f" Produção {recall['producao']['variante']} k={recall['producao']['k']}, "
                f"sem expansão: Recall@10={_pt(recall['producao']['metricas']['recall@10'])} "
                f"Hit@10={_pt(recall['producao']['metricas']['hit@10'])} "
                f"Recall@30={_pt(recall['producao']['metricas']['recall@30'])} "
                f"Hit@30={_pt(recall['producao']['metricas']['hit@30'])}."
            )
        )
    )


def _revalidacao_juiz() -> dict | None:
    if not REVALIDACAO.exists():
        return None
    linhas = carregar_jsonl(REVALIDACAO)
    mudaram = []
    for item in linhas:
        anterior = item.get("juiz_anterior")
        novo = (item.get("juiz") or {}).get("veredicto")
        if anterior != novo:
            mudaram.append({"id": item["id"], "anterior": anterior, "novo": novo})
    return {
        "n": len(linhas),
        "mudaram_n": len(mudaram),
        "mudaram": mudaram,
        "duvida": sum(1 for i in linhas if (i.get("juiz") or {}).get("veredicto") == "duvida"),
        "funil": "153→20→14→10",
    }


def main() -> None:
    cfg = carregar(RAIZ / "configs" / "exemplo_estagio1.yaml")
    rec_cfg = cfg.recuperacao
    candidatos = carregar_jsonl(GOLDEN / "candidatos_v0.jsonl")
    juiz = carregar_jsonl(GOLDEN / "piloto_juiz_opus.jsonl")
    revisao = carregar_jsonl(GOLDEN / "piloto_revisao_humana.jsonl")
    golden = carregar_jsonl(GOLDEN / "golden_piloto_v0.jsonl")
    rejeitados = carregar_jsonl(GOLDEN / "piloto_rejeitados.jsonl")

    juizes = [r["juiz"] for r in juiz if isinstance(r.get("juiz"), dict)]
    tok_in = [int(j["tokens_entrada"]) for j in juizes]
    tok_out = [int(j["tokens_saida"]) for j in juizes]
    lat = [float(j["latencia_s"]) for j in juizes]
    notas = [int(j["nota"]) for j in juizes]
    veredictos = contagem(juizes, "veredicto")
    decisoes = contagem(revisao, "decisao")
    recall = json.loads(RECALL.read_text(encoding="utf-8")) if RECALL.exists() else None

    payload = {
        "gerado_em": date.today().isoformat(),
        "fonte": "scripts/gerar_metricas_dashboard.py",
        "corpus": {
            "acordaos": 4903,
            "periodo": "2021–2026",
            "tokens_voto_acordao_est": 22_000_000,
            "tokens_com_relatorio_est": 96_000_000,
            "chunks_indexados": 41_806,
            "qdrant_sqlite_mb": 514,
            "indice": cfg.nome,
            "embedding": rec_cfg.embedding,
            "reranker": rec_cfg.reranker,
        },
        "arquitetura": {
            "chunking": "estrutural",
            "tamanho": 400,
            "sobreposicao": 50,
            "cabecalho": True,
            "variante": rec_cfg.variante,
            "k": rec_cfg.k,
            "k_candidatos": rec_cfg.k_candidatos,
            "filtros_fixos_secoes": ["Voto", "Acórdão"],
            "timeout_consulta_s": 180,
            "ollama_keep_alive": "30m",
            "hardware": "RTX 4090 24 GB",
            "num_ctx": {"qwen3:14b": 16384, "gemma2:9b": 8192},
        },
        "golden": {
            "candidatos": len(candidatos),
            "candidatos_por_tipo": contagem(candidatos, "tipo"),
            "piloto_juiz": len(juiz),
            "revisao_humana": len(revisao),
            "publicados": len(golden),
            "rejeitados": len(rejeitados),
            "publicados_por_tipo": contagem(golden, "tipo"),
            "decisoes_revisao": decisoes,
            "revisor": "Alexandre Ferreira Ponte",
            "funil": [
                {"etapa": "candidatos_v0", "n": len(candidatos)},
                {"etapa": "piloto_juiz_opus", "n": len(juiz)},
                {"etapa": "revisao_humana", "n": len(revisao)},
                {"etapa": "golden_piloto_v0", "n": len(golden)},
                {"etapa": "rejeitados", "n": len(rejeitados)},
            ],
        },
        "juiz_opus": {
            "modelo": "claude-opus-4-5",
            "n": len(juizes),
            "veredictos": veredictos,
            "tokens_entrada": {
                "soma": sum(tok_in),
                "media": round(st.mean(tok_in), 1),
                "min": min(tok_in),
                "max": max(tok_in),
            },
            "tokens_saida": {
                "soma": sum(tok_out),
                "media": round(st.mean(tok_out), 1),
                "min": min(tok_out),
                "max": max(tok_out),
            },
            "latencia_s": {
                "soma": round(sum(lat), 2),
                "media": round(st.mean(lat), 2),
                "p50": round(st.median(lat), 2),
                "min": round(min(lat), 3),
                "max": round(max(lat), 3),
            },
            "tok_s_saida_approx": round(sum(tok_out) / sum(lat), 2) if sum(lat) else 0,
            "nota_media": round(st.mean(notas), 2),
            "custo_usd_approx": 0.07,
        },
        "smokes": [
            {
                "modelo": "gemma2:9b",
                "provedor": "ollama",
                "status": "medido",
                "data": "2026-12-15",
                "segundos_approx": 7,
                "tokens_saida": 301,
                "tok_s": 58,
                "n_trechos": 10,
                "nota": "smoke SSE /api/perguntar",
            },
            {
                "modelo": "qwen3:14b",
                "provedor": "ollama",
                "status": "smoke_ok",
                "nota": "streaming OK; sem série formal salva",
            },
            {
                "modelo": "sabia-4",
                "provedor": "maritaca",
                "status": "smoke_ok",
                "nota": "geração OK; sem stream nativo (caminho não-stream)",
            },
            {
                "modelo": "gpt-5.2",
                "provedor": "openai",
                "status": "smoke_ok",
                "nota": "geração OK; sem série formal salva",
            },
        ],
        "experimentos": {
            "status": "piloto de recuperação medido" if recall else "pendente",
            "estagio1": _texto_estagio1(recall),
            "estagio2": "comparativo geradores + juiz LLM pendente",
            "meta_golden": "~100 pares revisados até 08/01/2027",
            "recuperacao": recall,
            "revalidacao_juiz": _revalidacao_juiz(),
            "ragas": _ragas(),
        },
    }

    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"escreveu {SAIDA.relative_to(RAIZ)} ({SAIDA.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
