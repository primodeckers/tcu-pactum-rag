"""Registra decisões da revisão humana da fila e da amostra da prata.

Grava uma linha por decisão em data/golden/prata_revisao_humana.jsonl, no padrão
do piloto (decisao = manter | editar | rejeitar), com pergunta_final quando a
pergunta também foi editada. Uma decisão nova para o mesmo id substitui a anterior.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/registrar_revisao_prata.py decisoes.json \\
      --revisor "Renê Estevam Deckers"
O JSON é uma lista de {"id", "decisao", "resposta_final"?, "pergunta_final"?, "tipo_final"?,
"acordaos_suporte_final"?, "observacoes"?}. tipo_final e acordaos_suporte_final mudam o tipo e o suporte.
"""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / "data" / "golden" / "prata_revisao_humana.jsonl"
FILA = RAIZ / "data" / "golden" / "prata_fila_revisao.jsonl"
AMOSTRA = RAIZ / "data" / "golden" / "prata_amostra_revisao.jsonl"
GOLDEN_V0 = RAIZ / "data" / "golden" / "golden_v0.jsonl"


def ler(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    return [json.loads(x) for x in caminho.read_text(encoding="utf-8").splitlines() if x.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("decisoes", type=Path)
    parser.add_argument("--revisor", required=True)
    args = parser.parse_args()

    prata = [x for x in ler(GOLDEN_V0) if x.get("nivel") == "prata"]
    ids_fila = {x["id"] for x in ler(FILA)}
    ids_amostra = {x["id"] for x in ler(AMOSTRA)}
    atuais = {r["id"]: r for r in ler(SAIDA)}
    # Ids já registrados valem mesmo quando o par virou ouro (nova decisão substitui a antiga).
    validos = {**atuais, **{x["id"]: x for x in prata + ler(AMOSTRA) + ler(FILA)}}
    novas = json.loads(args.decisoes.read_text(encoding="utf-8"))
    for d in novas:
        if d["id"] not in validos:
            raise SystemExit(f"{d['id']} não está na fila, na amostra nem na prata")
        if d["decisao"] not in {"manter", "editar", "rejeitar"}:
            raise SystemExit(f"{d['id']}: decisão inválida {d['decisao']!r}")
        if d["decisao"] == "editar" and not d.get("resposta_final"):
            raise SystemExit(f"{d['id']}: editar sem resposta_final")
        origem = validos[d["id"]]
        atuais[d["id"]] = {
            "id": d["id"],
            "tipo": origem["tipo"],
            "origem_revisao": (
                "fila" if d["id"] in ids_fila else "amostra" if d["id"] in ids_amostra
                else atuais.get(d["id"], {}).get("origem_revisao", "prata")
            ),
            "juiz_veredicto": (origem.get("juiz") or {}).get("veredicto", "aceita"),
            "decisao": d["decisao"],
            "pergunta_final": d.get("pergunta_final"),
            "tipo_final": d.get("tipo_final"),
            "acordaos_suporte_final": d.get("acordaos_suporte_final"),
            "resposta_final": d.get("resposta_final"),
            "observacoes": d.get("observacoes", ""),
            "revisado_por": [args.revisor],
            "data": date.today().isoformat(),
        }
    ordenadas = sorted(atuais.values(), key=lambda r: r["id"])
    SAIDA.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ordenadas),
        encoding="utf-8",
    )
    print(f"registradas={len(novas)} total={len(atuais)} arquivo={SAIDA}")


if __name__ == "__main__":
    main()
