"""Gera web/public/metricas.json a partir dos artefatos Golden + números fixos medidos.

Uso:
  .venv\\Scripts\\python.exe scripts/gerar_metricas_dashboard.py
"""

from __future__ import annotations

import json
import random
import statistics as st
from collections import Counter
from datetime import date
from pathlib import Path

from tcu_pactum.config import carregar
from tcu_pactum.evaluation.abstencao import taxas
from tcu_pactum.schema import TipoPergunta

RAIZ = Path(__file__).resolve().parents[1]
GOLDEN = RAIZ / "data" / "golden"
RECALL = RAIZ / "data" / "avaliacao" / "recall_piloto_v0.json"
RECALL_GOLDEN = {
    nivel: RAIZ / "data" / "avaliacao" / f"recall_golden_v0_{nivel}.json"
    for nivel in ("ouro", "prata")
}
REVALIDACAO = RAIZ / "data" / "golden" / "piloto_juiz_revalidacao_k30.jsonl"
RAGAS = RAIZ / "data" / "avaliacao" / "ragas_candidatos_v0.jsonl"
RAGAS_GERADORES = RAIZ / "data" / "avaliacao" / "ragas_geradores_piloto_k30.jsonl"
GERADORES = RAIZ / "data" / "avaliacao" / "geradores_piloto_k30.jsonl"
JUIZ_GERADORES = RAIZ / "data" / "avaliacao" / "juiz_geradores_piloto_k30.jsonl"
JUIZ_NOVO = "gpt-6.3-astra"
GERADORES_OURO = RAIZ / "data" / "avaliacao" / "geradores_golden_v0_ouro_k30.jsonl"
JUIZ_OURO = RAIZ / "data" / "avaliacao" / f"juiz_{JUIZ_NOVO}_golden_v0_ouro_k30.jsonl"
JUIZ_PILOTO_NOVO = RAIZ / "data" / "avaliacao" / f"juiz_{JUIZ_NOVO}_piloto_k30.jsonl"
MODELOS_OURO = ("gpt-5.2", "sabia-4", "qwen3:14b", "gemma3:12b")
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


def _smokes(geradores: dict | None) -> list[dict]:
    por = {m["modelo"]: m for m in (geradores or {}).get("modelos", [])}

    def serie(modelo: str, provedor: str) -> dict:
        medido = por.get(modelo)
        if not medido or medido.get("nota_juiz") is None:
            return {
                "modelo": modelo,
                "provedor": provedor,
                "status": "smoke_ok",
                "nota": "geração testada; sem série nos 10 pares",
            }
        return {
            "modelo": modelo,
            "provedor": provedor,
            "status": "medido",
            "nota_juiz": medido["nota_juiz"],
            "latencia_s": medido["latencia_s"],
            "nota": (
                f"10 pares, K = 30. Nota do juiz {_pt(medido['nota_juiz'])} "
                f"(de {medido['nota_min']} a {medido['nota_max']}). "
                f"Latência {_pt(medido['latencia_s'])} s. "
                f"Citação {_pt(medido['precisao_citacao'])} / {_pt(medido['revocacao_citacao'])}."
            ),
        }

    return [
        {
            "modelo": "gemma2:9b",
            "provedor": "ollama",
            "status": "truncado",
            "nota": (
                "Janela de 8.192 tokens. A entrada ficou em cerca de 4 mil tokens, "
                "não nos 30 chunks. A fidelidade RAGAS usa essa cauda e não se compara "
                "com Sabiá e GPT. O Golden piloto tem 10 pares, não 30."
            ),
        },
        serie("qwen3:14b", "ollama"),
        serie("gemma3:12b", "ollama"),
        serie("sabia-4", "maritaca"),
        serie("gpt-5.2", "openai"),
    ]


def _ragas_geradores() -> dict | None:
    if not RAGAS_GERADORES.exists():
        return None
    linhas = [r for r in carregar_jsonl(RAGAS_GERADORES) if not r.get("erro")]
    if not linhas:
        return None
    por: dict[str, list[dict]] = {}
    for linha in linhas:
        por.setdefault(str(linha.get("gerador")), []).append(linha)
    modelos = []
    for gerador, grupo in por.items():
        fid = [float(i["faithfulness"]) for i in grupo if i.get("faithfulness") is not None]
        corr = [
            float(i["factual_correctness"])
            for i in grupo
            if i.get("factual_correctness") is not None
        ]
        truncado = any(i.get("contexto") == "truncado" for i in grupo)
        modelos.append(
            {
                "gerador": gerador,
                "n": len(grupo),
                "avaliados": len(fid),
                "abstencoes": sum(1 for i in grupo if i.get("abstencao")),
                "fidelidade": round(st.mean(fid), 3) if fid else None,
                "correcao_factual": round(st.mean(corr), 3) if corr else None,
                "contexto": "truncado" if truncado else "k30",
                "comparavel": not truncado,
                "nota": grupo[0].get("nota") or "",
            }
        )
    return {
        "pares": 10,
        "juiz": linhas[0].get("juiz") or "",
        "modelos": modelos,
    }


def _pt(valor: float) -> str:
    return f"{valor:.2f}".replace(".", ",")


def _media(valores: list[float], casas: int = 3) -> float | None:
    return round(st.mean(valores), casas) if valores else None


def _familia_par(item_id: str, tipo: str) -> str:
    """O id não basta: sem_respaldo-005 e -014 viraram busca_direta em 29/12/2026."""
    if item_id.startswith("premissa_falsa"):
        return "premissa_falsa"
    if item_id.startswith("sem_respaldo") and tipo == "fora_de_escopo":
        return "sem_respaldo"
    return tipo


def _geradores(
    respostas: Path = GERADORES,
    juiz_path: Path = JUIZ_GERADORES,
    n_pares: int = 10,
    juiz_nome: str = "claude-opus-4-5",
) -> dict | None:
    if not respostas.exists():
        return None
    linhas = [r for r in carregar_jsonl(respostas) if not r.get("erro")]
    if not linhas:
        return None
    notas: dict[tuple[str, str], dict] = {}
    if juiz_path.exists():
        for registro in carregar_jsonl(juiz_path):
            if registro.get("erro") or registro.get("nota") is None:
                continue
            notas[(registro["id"], registro["modelo"])] = registro
    por_modelo: dict[str, list[dict]] = {}
    for linha in linhas:
        por_modelo.setdefault(linha["modelo"], []).append(linha)
    modelos = []
    for modelo, grupo in por_modelo.items():
        juiz = [notas[(g["id"], modelo)] for g in grupo if (g["id"], modelo) in notas]
        pior = min(juiz, key=lambda r: r["nota"]) if juiz else None
        por_tipo: dict[str, list[int]] = {}
        for j in juiz:
            por_tipo.setdefault(_familia_par(j["id"], j["tipo"]), []).append(j["nota"])
        modelos.append(
            {
                "modelo": modelo,
                "provedor": grupo[0]["provedor"],
                "n": len(grupo),
                "precisao_citacao": _media(
                    [g["precisao_citacao"] for g in grupo if g["precisao_citacao"] is not None]
                ),
                "revocacao_citacao": _media(
                    [g["revocacao_citacao"] for g in grupo if g["revocacao_citacao"] is not None]
                ),
                "latencia_s": _media(
                    [g["latencia_s"] for g in grupo if g["latencia_s"] is not None],
                    1,
                ),
                "tokens_entrada": sum(g["tokens_entrada"] for g in grupo),
                "tokens_saida": sum(g["tokens_saida"] for g in grupo),
                "abstencao": taxas(
                    [g["texto"] for g in grupo],
                    [TipoPergunta(g["tipo"]) for g in grupo],
                ),
                "nota_juiz": _media([j["nota"] for j in juiz], 1),
                "nota_min": min(j["nota"] for j in juiz) if juiz else None,
                "nota_max": max(j["nota"] for j in juiz) if juiz else None,
                "custo_juiz_usd": round(sum(j["custo_usd"] for j in juiz), 4) if juiz else None,
                "nota_por_tipo": {t: _media(v, 1) for t, v in sorted(por_tipo.items())},
                "exemplo_pior": (
                    None
                    if pior is None
                    else {"id": pior["id"], "nota": pior["nota"], "motivo": pior["motivo"]}
                ),
            }
        )
    custo = round(sum(m["custo_juiz_usd"] or 0 for m in modelos), 4)
    return {
        "n_pares": n_pares,
        "k": 30,
        "juiz": juiz_nome,
        "regua": "0 a 10",
        "custo_juiz_usd": custo,
        "modelos": modelos,
    }


def _comparacoes_ouro() -> list[dict] | None:
    """Diferença pareada de nota entre modelos vizinhos, com IC 95% por bootstrap.

    Fora os sem_respaldo que continuam sendo abstenção (007 e 015); 005 e 014 entram.
    """
    if not JUIZ_OURO.exists():
        return None
    nota = {
        (r["id"], r["modelo"]): r["nota"]
        for r in carregar_jsonl(JUIZ_OURO)
        if r.get("nota") is not None and _familia_par(r["id"], r["tipo"]) != "sem_respaldo"
    }
    ids = sorted({i for i, _ in nota})
    gerador = random.Random(20261221)
    saida = []
    for a, b in zip(MODELOS_OURO, MODELOS_OURO[1:], strict=False):
        dif = [nota[(i, a)] - nota[(i, b)] for i in ids if (i, a) in nota and (i, b) in nota]
        if not dif:
            continue
        medias = sorted(st.mean(gerador.choices(dif, k=len(dif))) for _ in range(5000))
        saida.append(
            {
                "a": a,
                "b": b,
                "n": len(dif),
                "diferenca": round(st.mean(dif), 2),
                "ic95": [round(medias[124], 2), round(medias[4874], 2)],
            }
        )
    return saida


def _juiz_piloto_comparado() -> list[dict] | None:
    """Média por modelo nos 10 pares: Opus antigo (240 caracteres) e o juiz novo."""
    if not JUIZ_PILOTO_NOVO.exists() or not JUIZ_GERADORES.exists():
        return None
    antigo: dict[str, list[int]] = {}
    for r in carregar_jsonl(JUIZ_GERADORES):
        if r.get("nota") is not None:
            antigo.setdefault(r["modelo"], []).append(r["nota"])
    novo: dict[str, list[int]] = {}
    for r in carregar_jsonl(JUIZ_PILOTO_NOVO):
        if r.get("nota") is not None:
            novo.setdefault(r["modelo"], []).append(r["nota"])
    return [
        {"modelo": m, "opus_antigo": _media(antigo.get(m, []), 1), "novo": _media(v, 1)}
        for m, v in sorted(novo.items(), key=lambda kv: -st.mean(kv[1]))
    ]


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


def _familia(item_id: str, tipo: str) -> str:
    return _familia_par(item_id, tipo)


def _golden_v0() -> dict | None:
    """Golden em dois níveis: ouro com revisão humana, prata só com o juiz Opus."""
    caminho = GOLDEN / "golden_v0.jsonl"
    if not caminho.exists():
        return None
    itens = carregar_jsonl(caminho)
    piloto = carregar_jsonl(GOLDEN / "piloto_revisao_humana.jsonl")
    prata_rev = carregar_jsonl(GOLDEN / "prata_revisao_humana.jsonl")
    amostra_ids = {i["id"] for i in carregar_jsonl(GOLDEN / "prata_amostra_revisao.jsonl")}
    decisoes = Counter(r["decisao"] for r in piloto + prata_rev)
    amostra = Counter(r["decisao"] for r in prata_rev if r["id"] in amostra_ids)
    por_nivel: dict[str, dict[str, int]] = {}
    for i in itens:
        tipos = por_nivel.setdefault(str(i.get("nivel")), {})
        familia = _familia(i["id"], i["tipo"])
        tipos[familia] = tipos.get(familia, 0) + 1
    niveis = Counter(str(i.get("nivel")) for i in itens)
    return {
        "total": len(itens),
        "ouro": niveis.get("ouro", 0),
        "prata": niveis.get("prata", 0),
        "por_nivel_tipo": por_nivel,
        "revisados_humano": len(piloto) + len(prata_rev),
        "rejeitados": decisoes.get("rejeitar", 0),
        "decisoes": dict(decisoes),
        "amostra_prata": {
            "n": len(amostra_ids),
            "manter": amostra.get("manter", 0),
            "editar": amostra.get("editar", 0),
            "rejeitar": amostra.get("rejeitar", 0),
        },
        "revisores": "Alexandre Ferreira Ponte (piloto) e Renê Estevam Deckers (fila e amostra)",
    }


def _recall_golden() -> dict | None:
    saida = {}
    for nivel, caminho in RECALL_GOLDEN.items():
        if not caminho.exists():
            continue
        d = json.loads(caminho.read_text(encoding="utf-8"))
        evolucao = [i for i in d["itens"] if i["tipo"] == "evolucao"]
        saida[nivel] = {
            "data": d["data"],
            "pares": d["pares"],
            "n": d["n"],
            "sem_gabarito": len(d["sem_gabarito"]),
            "k_chunks": d["producao"]["k_chunks"],
            "metricas": d["metricas"],
            "por_tipo": d["por_tipo_producao"],
            "fora_dos_30": len(d["fora_dos_30"]),
            "evolucao_n": len(evolucao),
            "evolucao_incompletos": sum(
                any(g["producao"] is None for g in i["gabarito"]) for i in evolucao
            ),
        }
    return saida or None


def _texto_golden(rg: dict | None) -> str | None:
    if not rg or "ouro" not in rg:
        return None
    o = rg["ouro"]["metricas"]["producao"]
    texto = (
        f"Golden v0, {rg['ouro']['n']} pares ouro com gabarito, produção k=30: "
        f"Recall@10={_pt(o['recall@10'])} Recall@30={_pt(o['recall@30'])} "
        f"Hit@30={_pt(o['hit@30'])} MRR={_pt(o['mrr'])}."
    )
    if "prata" in rg:
        p = rg["prata"]["metricas"]["producao"]
        texto += (
            f" Prata ({rg['prata']['n']}): Recall@10={_pt(p['recall@10'])} "
            f"Recall@30={_pt(p['recall@30'])} Hit@30={_pt(p['hit@30'])}."
        )
    return texto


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
    geradores = _geradores()
    geradores_ouro = _geradores(GERADORES_OURO, JUIZ_OURO, 51, JUIZ_NOVO)
    golden_v0 = _golden_v0()
    recall_golden = _recall_golden()
    if golden_v0:
        funil = [
            {"etapa": "candidatos_v0", "n": len(candidatos)},
            {"etapa": "juiz_opus", "n": len(candidatos)},
            {"etapa": "revisao_humana", "n": golden_v0["revisados_humano"]},
            {"etapa": "ouro", "n": golden_v0["ouro"]},
            {"etapa": "prata", "n": golden_v0["prata"]},
        ]
    else:
        funil = [
            {"etapa": "candidatos_v0", "n": len(candidatos)},
            {"etapa": "piloto_juiz_opus", "n": len(juiz)},
            {"etapa": "revisao_humana", "n": len(revisao)},
            {"etapa": "golden_piloto_v0", "n": len(golden)},
            {"etapa": "rejeitados", "n": len(rejeitados)},
        ]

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
            # Experimento dos 10 pares: o prompt com 30 chunks tem ~23 mil tokens e o
            # Ollama avalia só metade de num_ctx; 32768 leva o prompt inteiro.
            "num_ctx_experimento": {"qwen3:14b": 32768, "gemma3:12b": 32768},
        },
        "golden": {
            "candidatos": len(candidatos),
            "candidatos_por_tipo": contagem(candidatos, "tipo"),
            "piloto_juiz": len(juiz),
            "revisao_humana": len(revisao),
            "publicados": golden_v0["total"] if golden_v0 else len(golden),
            "rejeitados": golden_v0["rejeitados"] if golden_v0 else len(rejeitados),
            "publicados_por_tipo": (
                contagem(carregar_jsonl(GOLDEN / "golden_v0.jsonl"), "tipo")
                if golden_v0
                else contagem(golden, "tipo")
            ),
            "decisoes_revisao": golden_v0["decisoes"] if golden_v0 else decisoes,
            "revisor": golden_v0["revisores"] if golden_v0 else "Alexandre Ferreira Ponte",
            "funil": funil,
            "v0": golden_v0,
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
        "smokes": _smokes(geradores),
        "experimentos": {
            "status": (
                "recuperação medida no Golden v0"
                if recall_golden
                else "piloto de recuperação medido"
                if recall
                else "pendente"
            ),
            "estagio1": _texto_golden(recall_golden) or _texto_estagio1(recall),
            "estagio2": (
                "Quatro geradores nos 51 pares ouro, busca de produção k=30, "
                f"juiz {JUIZ_NOVO} cego ao modelo e com os chunks inteiros"
                if geradores_ouro
                else "Qwen, Sabiá e GPT nos 10 pares, busca de produção k=30, com nota do Opus"
                if geradores
                else "comparativo geradores + juiz LLM pendente"
            ),
            "geradores": geradores,
            "geradores_ouro": geradores_ouro,
            "comparacoes_ouro": _comparacoes_ouro(),
            "juiz_piloto_comparado": _juiz_piloto_comparado(),
            "ragas_geradores": _ragas_geradores(),
            "meta_golden": "~100 pares revisados até 08/01/2027",
            "recuperacao": recall,
            "recuperacao_golden": recall_golden,
            "revalidacao_juiz": _revalidacao_juiz(),
            "ragas": _ragas(),
        },
    }

    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"escreveu {SAIDA.relative_to(RAIZ)} ({SAIDA.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
