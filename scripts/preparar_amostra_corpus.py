"""Monta o roteiro de conferência do corpus limpo (extração do HTML e recorte).

Sorteia 30 acórdãos do corpus (5 por ano, semente fixa) e mostra, para cada um, o HTML
original do CSV ao lado do texto extraído, com alguns sinais automáticos. O revisor
responde duas perguntas: a extração está correta? o acórdão pertence a licitações e contratos?
Não chama API.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/preparar_amostra_corpus.py
Saída: docs/CONFERENCIA_CORPUS.md
"""

from __future__ import annotations

import csv
import json
import random
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
csv.field_size_limit(sys.maxsize)
ANOS = range(2021, 2027)
POR_ANO = 5
LICIT = re.compile(r"licita|preg[ãa]o|inexigib|dispensa|registro\s+de\s+pre[çc]os|\b8\.?666\b|\b14\.?133\b", re.I)
TAG = re.compile(r"<[^>]+>")


def cortar(t: str, n: int) -> str:
    t = " ".join(t.split())
    return t if len(t) <= n else t[:n].rstrip() + " [...]"


def main() -> None:
    corpus = [json.loads(x) for x in (RAIZ / "data/processed/acordaos.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    rng = random.Random(20261231)
    escolhidos = []
    for ano in ANOS:
        pool = sorted((a for a in corpus if a["ref"]["ano"] == ano), key=lambda a: a["key"])
        escolhidos += rng.sample(pool, POR_ANO)
    rng.shuffle(escolhidos)
    chaves = {a["key"] for a in escolhidos}

    brutos: dict[str, dict] = {}
    for ano in ANOS:
        with (RAIZ / f"data/raw/acordao-completo-{ano}.csv").open(encoding="utf-8-sig", newline="") as f:
            cab = f.readline(); f.seek(0)
            delim = max("|;,\t", key=cab.count)
            for linha in csv.DictReader(f, delimiter=delim):
                if (linha.get("KEY") or "").strip() in chaves:
                    brutos[linha["KEY"].strip()] = linha

    L = ["# Conferência do corpus limpo (extração e recorte)", "",
         "Amostra de 30 acórdãos (5 por ano, semente fixa). Para cada um, responda duas perguntas:", "",
         "1. **Extração:** o texto extraído reproduz o HTML original sem perder trechos nem deixar lixo (tags, entidades, cabeçalhos repetidos, seção trocada)? Responda **ok**, **parcial** ou **erro**, e diga o que viu.",
         "2. **Recorte:** o acórdão trata de licitação ou contrato administrativo? Responda **sim** ou **não** (ex.: aposentadoria, pensão e tomada de contas de convênio sem licitação são **não**).", "",
         "Os sinais automáticos ajudam, mas não substituem a leitura: `razão` é o tamanho do texto extraído dividido pelo do HTML sem tags (perto de 1 é bom; abaixo de 0,85 merece olhar).", ""]
    for i, a in enumerate(escolhidos, 1):
        r = a["ref"]; raw = brutos[a["key"]]
        sec = a["secoes"]
        def txt(x):
            v = sec.get(x, []); return "\n".join(v) if isinstance(v, list) else str(v)
        razoes = []
        for col, nome in (("RELATORIO", "Relatório"), ("VOTO", "Voto"), ("ACORDAO", "Acórdão")):
            bruto = " ".join(TAG.sub(" ", raw.get(col) or "").split())
            ext = " ".join(txt(nome).split())
            razoes.append(f"{nome}: {len(ext)}/{len(bruto)} = {len(ext)/len(bruto):.2f}" if bruto else f"{nome}: sem texto")
        resto = sum(1 for n in ("Relatório", "Voto", "Acórdão") if re.search(r"<[a-z/]|&[a-z]+;|&#", txt(n)))
        meta = "\n".join([a["assunto"], *([sec["Sumário"]] if isinstance(sec.get("Sumário"), str) else sec.get("Sumário", []))])
        gatilho = "regime " + a["regime"] if a["regime"] != "nenhum" else "assunto/sumário cita licitação"
        trecho_lic = LICIT.search(meta)
        L += [f"## C{i}. Acórdão {r['numero']}/{r['ano']}-{r['colegiado']} (`{a['key']}`)", "",
              f"**Tipo de processo:** {a['tipo_processo']}  ", f"**Assunto:** {cortar(a['assunto'], 300)}  ",
              f"**Entrou no recorte por:** {gatilho}" + (f" (termo: “{trecho_lic.group(0)}”)" if trecho_lic and a['regime'] == 'nenhum' else "") + "  ",
              f"**Sumário:** {cortar(meta.split(chr(10),1)[-1], 500)}", "",
              f"**Sinais automáticos:** {'; '.join(razoes)}; restos de HTML no texto extraído: {resto} seção(ões).", "",
              "**HTML original (início do Voto):**", "", "```", cortar(raw.get("VOTO") or "", 500), "```", "",
              "**Texto extraído (início do Voto):**", "", "> " + cortar(txt("Voto"), 500), "",
              "**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  ",
              "**Recorte, trata de licitação ou contrato?** ____ (sim / não)", "", "---", ""]
    (RAIZ / "docs" / "CONFERENCIA_CORPUS.md").write_text("\n".join(L), encoding="utf-8")
    print(f"{len(escolhidos)} acórdãos")


if __name__ == "__main__":
    main()
