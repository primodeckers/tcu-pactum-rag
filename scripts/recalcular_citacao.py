"""Recalcula precisão, revocação, ambíguas e fora do contexto das respostas já geradas.

Existe porque o extrator de citações não via o negrito do markdown (`Acórdão **547/2026**`) e
subestimava o GPT. Não chama modelo nem API: relê `texto` e os contextos gravados e reescreve
só os quatro campos de citação. Mostra a média por modelo antes e depois.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/recalcular_citacao.py
"""

from __future__ import annotations

import json
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

from tcu_pactum.evaluation.citacao import avaliar_citacoes
from tcu_pactum.schema import RefAcordao

RAIZ = Path(__file__).resolve().parents[1]
AV = RAIZ / "data" / "avaliacao"
PARES = [
    (AV / "geradores_piloto_k30.jsonl", AV / "contextos_piloto_k30.jsonl"),
    (AV / "geradores_golden_v0_ouro_k30.jsonl", AV / "contextos_golden_v0_ouro_k30.jsonl"),
]
CAMPOS = ("precisao_citacao", "revocacao_citacao", "ambiguas", "fora_do_contexto")


def ler(caminho: Path) -> list[dict]:
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def media(valores: list[float | None]) -> str:
    uteis = [v for v in valores if v is not None]
    return f"{st.mean(uteis):.2f}" if uteis else "—"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    for respostas_arq, contextos_arq in PARES:
        respostas = ler(respostas_arq)
        contextos = {c["id"]: c for c in ler(contextos_arq)}
        antes: dict[str, list[dict]] = defaultdict(list)
        depois: dict[str, list[dict]] = defaultdict(list)
        mudaram = 0
        for r in respostas:
            if r.get("erro"):
                continue
            ctx = contextos[r["id"]]
            gabarito = [RefAcordao.model_validate(a) for a in ctx["acordaos_suporte"]]
            no_contexto = [RefAcordao.model_validate(c["chunk"]["ref"]) for c in ctx["candidatos"]]
            nova = avaliar_citacoes(r["texto"], gabarito, no_contexto)
            novos = {
                "precisao_citacao": nova.precisao,
                "revocacao_citacao": nova.revocacao,
                "ambiguas": nova.ambiguas,
                "fora_do_contexto": nova.fora_do_contexto,
            }
            antes[r["modelo"]].append({c: r[c] for c in CAMPOS})
            depois[r["modelo"]].append(novos)
            if any(r[c] != novos[c] for c in CAMPOS):
                mudaram += 1
            r.update(novos)
        respostas_arq.write_text(
            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in respostas), encoding="utf-8"
        )
        print(f"\n{respostas_arq.name}: {mudaram} respostas mudaram")
        for modelo in antes:
            a, d = antes[modelo], depois[modelo]
            print(
                f"  {modelo}: precisao {media([x['precisao_citacao'] for x in a])} -> "
                f"{media([x['precisao_citacao'] for x in d])}; revocacao "
                f"{media([x['revocacao_citacao'] for x in a])} -> "
                f"{media([x['revocacao_citacao'] for x in d])}"
            )


if __name__ == "__main__":
    main()
