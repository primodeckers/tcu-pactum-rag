"""Prepara o roteiro de conferência de pares da prata com resposta (multi_hop, premissa_falsa, busca_direta).

Para cada par da prata do tipo pedido mostra a pergunta, a resposta de referência, os
acórdãos de suporte com a posição na busca (`suporte_nos_30`), o veredicto do Opus e o
enunciado de origem (texto da jurisprudência selecionada), que é contra o que o revisor confere.
Não decide nada, não roda busca nem chama modelo e não altera o `golden_v0.jsonl`.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/preparar_conferencia_prata.py multi_hop
  .venv/Scripts/python.exe scripts/preparar_conferencia_prata.py busca_direta --ids 018,042
Grava docs/CONFERENCIA_<TIPO>.md.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
GOLDEN = RAIZ / "data" / "golden" / "golden_v0.jsonl"
JUIZ = RAIZ / "data" / "golden" / "prata_juiz_opus.jsonl"
ENUNCIADOS = RAIZ / "data" / "raw" / "jurisprudencia-selecionada.csv"
EXCERTO_MAX = 900


def ler(caminho: Path) -> list[dict]:
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def limpar(html: str) -> str:
    texto = re.sub(r"<[^>]+>", " ", html or "")
    texto = texto.replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", texto).strip()


def carregar_enunciados(chaves: set[str]) -> dict[str, dict]:
    csv.field_size_limit(sys.maxsize)
    achados: dict[str, dict] = {}
    with ENUNCIADOS.open(encoding="utf-8-sig", newline="") as f:
        for linha in csv.DictReader(f, delimiter="|", quotechar='"'):
            if linha.get("KEY") in chaves:
                achados[linha["KEY"]] = linha
    return achados


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("tipo", choices=["multi_hop", "premissa_falsa", "busca_direta"])
    ap.add_argument("--ids", help="números a conferir, separados por vírgula (padrão: todos da prata)")
    args = ap.parse_args()

    escolhidos = {f"{args.tipo}-{n.strip()}" for n in args.ids.split(",")} if args.ids else None
    juiz = {j["id"]: j for j in ler(JUIZ)}
    pares = sorted(
        (
            g
            for g in ler(GOLDEN)
            if g["nivel"] == "prata"
            and g["id"].startswith(args.tipo + "-")
            and (escolhidos is None or g["id"] in escolhidos)
        ),
        key=lambda g: g["id"],
    )
    chaves = {c.strip() for g in pares for c in (g.get("enunciado_origem") or "").split(",") if c.strip()}
    enunciados = carregar_enunciados(chaves)

    md = [
        f"# Conferência dos `{args.tipo}` da prata ({len(pares)} pares)",
        "",
        "Roteiro gerado pelo `scripts/preparar_conferencia_prata.py`. Cada par foi gerado por um LLM a partir do",
        "**enunciado de origem** e aceito só pelo juiz Opus, sem humano. A conferência é contra esse enunciado:",
        "",
        "- a pergunta é clara e o enunciado a responde;",
        "- cada afirmação da resposta de referência está no enunciado (nada de tese trocada, invertida ou inventada);",
        "- os acórdãos de suporte são os que sustentam a resposta (e não falta nenhum);",
        "- no `multi_hop`, a resposta precisa juntar mesmo os dois acórdãos.",
        "",
        "**Suporte nos 30** mostra a posição de cada acórdão de suporte na busca de produção (ou `fora`). "
        "Não é motivo para rejeitar o par: aparece no Recall.",
        "",
        "Decisão: **manter** (ouro como está), **editar** (escrever a resposta final e, se preciso, a pergunta) ou **rejeitar**. "
        "Quem assina é o revisor.",
        "",
    ]
    for g in pares:
        j = juiz.get(g["id"], {})
        v = j.get("juiz", {})
        pos = (j.get("suporte_nos_30") or {}).get("posicao", {})
        md += [f"## {g['id']}", "", f"**Pergunta:** {g['pergunta']}", "", f"**Resposta de referência:** {g['resposta_referencia']}", ""]
        suporte = [f"{a['numero']}/{a['ano']}-{a['colegiado']}" for a in g["acordaos_suporte"]]
        md += ["**Acórdãos de suporte (posição na busca):** " + "; ".join(f"{s} ({pos.get(s, '?')})" for s in suporte), ""]
        md += [f"**Opus:** {v.get('veredicto')} (nota {v.get('nota')}). {v.get('motivo', '')}", ""]
        for chave in [c.strip() for c in (g.get("enunciado_origem") or "").split(",") if c.strip()]:
            e = enunciados.get(chave)
            if not e:
                md += [f"**Enunciado {chave}:** não encontrado no CSV.", ""]
                continue
            excerto = limpar(e.get("EXCERTO"))
            if len(excerto) > EXCERTO_MAX:
                excerto = excerto[: EXCERTO_MAX - 1].rstrip() + "…"
            md += [
                f"**Enunciado de origem** ({e['NUMACORDAO']}/{e['ANOACORDAO']}-{e['COLEGIADO']}, {e.get('TEMA', '')}):",
                "",
                f"> {limpar(e['ENUNCIADO'])}",
                "",
            ]
            if excerto:
                md += [f"Excerto do voto: {excerto}", ""]
        md += ["Decisão: ____  Observação: ____", ""]
    saida = RAIZ / "docs" / f"CONFERENCIA_{args.tipo.upper()}.md"
    saida.write_text("\n".join(md), encoding="utf-8", newline="")
    print(f"gravou {saida.name} ({len(pares)} pares, {len(enunciados)} enunciados achados de {len(chaves)})")


if __name__ == "__main__":
    main()
