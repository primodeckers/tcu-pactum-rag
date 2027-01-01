"""Monta o roteiro das duas amostras humanas do relatório (seção 8).

Parte A: 15 respostas ruins com a categoria de erro dada por Claude Code, para o
revisor concordar ou corrigir (taxonomia). Parte B: 16 respostas sorteadas entre as 204,
sem nota nem motivo do juiz, para o revisor dar nota de 0 a 10 (concordância com humano).
Não chama API. Semente fixa.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/preparar_conferencia_humana.py
Saída: docs/CONFERENCIA_AMOSTRA_HUMANA.md e data/avaliacao/amostra_humana_gabarito.json
(o segundo guarda as notas do juiz e fica fora do roteiro para não enviesar a Parte B).
"""

from __future__ import annotations

import json
import random
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
AV = RAIZ / "data" / "avaliacao"
NOMES = {"M1": "Atribuição indevida", "M2": "Omissão do acórdão ou da tese central", "M3": "Inversão da tese",
         "M4": "Generalização", "M5": "Regime ou vigência (8.666 x 14.133)", "M6": "Confusão de conceitos",
         "M7": "Abstenção indevida"}
COTAS = {"M1": 5, "M3": 3, "M2": 2, "M4": 2, "M5": 1, "M6": 1, "M7": 1}


def ler(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]


def suporte(g: dict) -> str:
    return "; ".join(f"{a['numero']}/{a['ano']}-{a.get('colegiado') or ''}".rstrip("-") for a in g["acordaos_suporte"])


def bloco_base(g: dict, r: dict) -> list[str]:
    return [f"**Tipo:** {g['tipo']}  ", f"**Pergunta:** {g['pergunta']}", "",
            f"**Resposta de referência:** {g['resposta_referencia']}", "",
            f"**Acórdãos de suporte:** {suporte(g)}", "", "**Resposta do modelo:**", "",
            *("> " + ln for ln in r["texto"].strip().splitlines()), ""]


def main() -> None:
    golden = {x["id"]: x for x in ler(RAIZ / "data" / "golden" / "golden_v0.jsonl")}
    resp = {(r["id"], r["modelo"]): r for r in ler(AV / "geradores_golden_v0_ouro_k30.jsonl")}
    juiz = {(j["id"], j["modelo"]): j for j in ler(AV / "juiz_gpt-6.3-astra_golden_v0_ouro_k30.jsonl")}
    manual = [m for m in ler(AV / "taxonomia_manual_golden_v0_ouro.jsonl") if not m["gabarito_em_revisao"]]
    rng = random.Random(20261231)

    a: list[dict] = []
    for cat, n in COTAS.items():
        pool = sorted((m for m in manual if m["principal"] == cat), key=lambda m: (m["id"], m["modelo"]))
        a += rng.sample(pool, min(n, len(pool)))
    usados = {(m["id"], m["modelo"]) for m in a}
    pool_b = sorted(k for k in resp if k not in usados and k[0] in golden and golden[k[0]]["tipo"] != "fora_de_escopo")
    modelos = sorted({k[1] for k in pool_b})
    b: list[tuple[str, str]] = []
    for m in modelos:
        b += rng.sample([k for k in pool_b if k[1] == m], 4)
    rng.shuffle(b)

    L = ["# Conferência humana: taxonomia de erros e juiz às cegas", "",
         "Duas tarefas curtas, sem rodar nada. Preencha no arquivo e me diga; eu registro e atualizo o relatório (seção 8).", "",
         "Categorias: " + "; ".join(f"**{k}** {v}" for k, v in NOMES.items()) + ".", "",
         "## Parte A. Taxonomia (15 respostas com nota ≤ 5)", "",
         "Para cada caso, diga se concorda com a categoria principal dada por Claude Code (com base no motivo do juiz). "
         "Se não, escreva a categoria certa.", ""]
    for i, m in enumerate(a, 1):
        r, g = resp[(m["id"], m["modelo"])], golden[m["id"]]
        j = juiz[(m["id"], m["modelo"])]
        L += [f"### A{i}. {m['id']} — {m['modelo']}", "", *bloco_base(g, r),
              f"**Nota do juiz:** {j['nota']}. **Motivo do juiz:** {j['motivo']}", "",
              f"**Categoria dada:** {m['principal']} ({NOMES.get(m['principal'], '')}); secundárias: {', '.join(m['secundarias']) or '—'}", "",
              "**Concorda?** ____  **Categoria certa (se não):** ____", "", "---", ""]
    L += ["## Parte B. Nota às cegas (16 respostas)", "",
          "Aqui não aparece nota nem motivo do juiz. Dê uma nota de 0 a 10 pela resposta de referência e pelos acórdãos de suporte: "
          "10 = correta e completa; 5 = cita o acórdão certo mas afirma algo que ele não sustenta; 0 = errada ou inventada. "
          "Não consulte as notas dos juízes antes de terminar.", ""]
    for i, k in enumerate(b, 1):
        L += [f"### B{i}. {k[0]}", "", *bloco_base(golden[k[0]], resp[k]), "**Sua nota (0 a 10):** ____", "", "---", ""]
    (RAIZ / "docs" / "CONFERENCIA_AMOSTRA_HUMANA.md").write_text("\n".join(L), encoding="utf-8")
    gab = {"A": [{"rotulo": f"A{i}", "id": m["id"], "modelo": m["modelo"], "principal": m["principal"]} for i, m in enumerate(a, 1)],
           "B": [{"rotulo": f"B{i}", "id": k[0], "modelo": k[1], "nota_astra": float(juiz[k]["nota"])} for i, k in enumerate(b, 1)]}
    (AV / "amostra_humana_gabarito.json").write_text(json.dumps(gab, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"A={len(a)} B={len(b)} modelos_B={modelos}")


if __name__ == "__main__":
    main()
