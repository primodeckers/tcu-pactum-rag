"""Roteiro de conferência dos 5 pares ouro reescritos em 29/12 (sem_respaldo-005 e 014, multi_hop-006, 011 e 034).

Para cada par mostra a pergunta, a resposta de referência e, de cada acórdão de suporte, o sumário,
o dispositivo e os 4 trechos de Voto/Relatório mais parecidos com a resposta (por palavras em comum),
para o revisor conferir cada afirmação. Grava docs/CONFERENCIA_REESCRITOS.md.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
IDS = ["sem_respaldo-005", "sem_respaldo-014", "multi_hop-006", "multi_hop-011", "multi_hop-034"]
PARES = None


def palavras(t: str) -> set[str]:
    return {p for p in re.findall(r"\w{5,}", t.lower())}


def trechos(secao: str, nome: str) -> list[tuple[str, str]]:
    blocos = [b.strip() for b in re.split(r"\n\s*\n|(?<=\.)\s{2,}", secao) if len(b.strip()) > 200]
    if len(blocos) < 3:
        blocos = [secao[i : i + 1200] for i in range(0, len(secao), 1000)]
    return [(nome, b) for b in blocos]


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    golden = {}
    for l in (RAIZ / "data/golden/golden_v0.jsonl").read_text(encoding="utf-8").splitlines():
        if l.strip():
            r = json.loads(l)
            golden[r["id"]] = r
    precisa = {(a["numero"], a["ano"]) for i in IDS for a in golden[i]["acordaos_suporte"]}
    acordaos = {}
    with (RAIZ / "data/processed/acordaos.jsonl").open(encoding="utf-8") as f:
        for l in f:
            if not l.strip():
                continue
            a = json.loads(l)
            k = (a["ref"]["numero"], a["ref"]["ano"])
            if k in precisa:
                acordaos[k] = a
    out = [
        "# Conferência dos 5 pares ouro reescritos em 29/12\n",
        "As respostas de referência abaixo foram **redigidas por Claude Code** a partir dos trechos recuperados; "
        "o revisor ainda não as leu contra o acórdão inteiro. Para cada par:\n",
        "- cada afirmação da resposta de referência aparece no acórdão indicado (e só nele, no `multi_hop`);",
        "- a pergunta é clara e a resposta a responde;",
        "- os acórdãos de suporte são os certos.\n",
        "Os trechos abaixo são os mais parecidos com a resposta, **não o acórdão inteiro**: se a afirmação não aparecer, "
        "abra o inteiro no portal do TCU antes de decidir. Decisão: **manter**, **editar** (escreva a resposta final) ou **rejeitar**.\n",
    ]
    for i in IDS:
        g = golden[i]
        out += [f"## {i}\n", f"**Tipo:** {g['tipo']}  \n**Pergunta:** {g['pergunta']}\n",
                f"**Resposta de referência:** {g['resposta_referencia']}\n", f"**Observações do registro:** {g.get('observacoes') or '-'}\n"]
        alvo = palavras(g["resposta_referencia"] + " " + g["pergunta"])
        for ref in g["acordaos_suporte"]:
            a = acordaos[(ref["numero"], ref["ano"])]
            s = {k: (v if isinstance(v, str) else "\n\n".join(str(x) for x in v)) for k, v in a["secoes"].items()}
            out += [f"### Acórdão {ref['numero']}/{ref['ano']}-{ref.get('colegiado')} (`{a['key']}`)\n",
                    f"**Sumário:** {s.get('Sumário', '').strip()}\n"]
            disp = s.get("Acórdão", "").strip()
            out += [f"**Dispositivo (início):** {disp[:2500]}\n"]
            cand = trechos(s.get("Voto", ""), "Voto") + trechos(s.get("Relatório", ""), "Relatório")
            cand.sort(key=lambda t: -len(alvo & palavras(t[1])) / (len(palavras(t[1])) ** 0.5 + 1))
            for nome, b in cand[:4]:
                out.append(f"> **{nome}:** {b[:1400]}\n")
        out += ["**Decisão:** ____  **Resposta final / observação:** ____\n", "---\n"]
    destino = RAIZ / "docs" / "CONFERENCIA_REESCRITOS.md"
    destino.write_text("\n".join(out), encoding="utf-8")
    print(destino, len("\n".join(out)))


if __name__ == "__main__":
    main()
