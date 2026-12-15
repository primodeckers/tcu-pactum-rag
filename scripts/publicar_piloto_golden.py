"""Publica o Golden piloto a partir da revisão humana.

Lê:
  data/golden/candidatos_v0.jsonl
  data/golden/piloto_revisao_humana.jsonl

Grava:
  data/golden/golden_piloto_v0.jsonl   — só manter/editar
  data/golden/piloto_rejeitados.jsonl  — rejeitar (auditoria)

Uso (PowerShell — sem aspas, ou com aspas simples):
  .venv\\Scripts\\python.exe scripts/publicar_piloto_golden.py --revisor Alexandre Ferreira Ponte
  .venv\\Scripts\\python.exe scripts/publicar_piloto_golden.py --revisor 'Alexandre Ferreira Ponte'
  .venv\\Scripts\\python.exe scripts/publicar_piloto_golden.py
      (pede o nome interativamente)
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from tcu_pactum.schema import ItemGolden

RAIZ = Path(__file__).resolve().parents[1]
CANDIDATOS = RAIZ / "data" / "golden" / "candidatos_v0.jsonl"
REVISAO = RAIZ / "data" / "golden" / "piloto_revisao_humana.jsonl"
SAIDA = RAIZ / "data" / "golden" / "golden_piloto_v0.jsonl"
REJEITADOS = RAIZ / "data" / "golden" / "piloto_rejeitados.jsonl"

NOTA_CURADORIA = (
    "Curadoria humana responsável; assistência de juiz Opus (API) e Claude Code "
    "na triagem. Ver piloto_juiz_opus.jsonl e piloto_revisao_humana.jsonl."
)


def _ler_jsonl(caminho: Path) -> list[dict]:
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def _escrever_jsonl(caminho: Path, itens: list[dict]) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with caminho.open("w", encoding="utf-8") as f:
        for item in itens:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    # nargs='+' evita o drama de aspas no PowerShell: --revisor Nome Sobrenome
    parser.add_argument(
        "--revisor",
        nargs="+",
        default=None,
        help="Nome de quem assume a curadoria humana (pode ser várias palavras, sem aspas).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Só mostra contagens, não grava arquivos.",
    )
    args = parser.parse_args()
    if args.revisor:
        revisor = " ".join(args.revisor).strip()
    else:
        revisor = input("Nome do revisor humano (vai em revisado_por): ").strip()
    if not revisor:
        raise SystemExit("informe o nome do revisor (--revisor ou no prompt)")

    por_id = {c["id"]: c for c in _ler_jsonl(CANDIDATOS)}
    revisoes = _ler_jsonl(REVISAO)
    if not revisoes:
        raise SystemExit(f"revisão vazia: {REVISAO}")

    golden: list[dict] = []
    rejeitados: list[dict] = []
    contagem: Counter[str] = Counter()

    for rev in revisoes:
        decisao = str(rev.get("decisao", "")).lower().strip()
        contagem[decisao] += 1
        cid = rev["id"]
        base = por_id.get(cid)
        if base is None:
            raise SystemExit(f"id {cid} não está em {CANDIDATOS.name}")

        if decisao == "rejeitar":
            rejeitados.append(
                {
                    "id": cid,
                    "decisao": "rejeitar",
                    "observacoes": rev.get("observacoes", ""),
                    "revisado_por": [revisor],
                }
            )
            continue

        if decisao not in {"manter", "editar"}:
            raise SystemExit(f"decisão inválida em {cid}: {decisao!r}")

        resposta = (rev.get("resposta_final") or "").strip()
        if decisao == "manter" and not resposta:
            resposta = base["resposta_referencia"]
        if not resposta:
            raise SystemExit(f"{cid}: editar/manter sem resposta_final")

        obs_parts = [NOTA_CURADORIA, f"decisao_piloto={decisao}"]
        if rev.get("observacoes"):
            obs_parts.append(str(rev["observacoes"]).strip())

        item = ItemGolden.model_validate(
            {
                **base,
                "resposta_referencia": resposta,
                "revisado_por": [revisor],
                "observacoes": " | ".join(obs_parts),
            }
        )
        golden.append(item.model_dump(mode="json"))

    print(f"revisao={len(revisoes)} contagem={dict(contagem)}")
    print(f"golden={len(golden)} rejeitados={len(rejeitados)} revisor={revisor!r}")

    if args.dry_run:
        print("dry-run: nada gravado")
        return

    _escrever_jsonl(SAIDA, golden)
    _escrever_jsonl(REJEITADOS, rejeitados)
    print(f"gravou {SAIDA}")
    print(f"gravou {REJEITADOS}")
    print("PUBLICAR_OK")


if __name__ == "__main__":
    main()
