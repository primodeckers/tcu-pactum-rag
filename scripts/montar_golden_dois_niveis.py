"""Monta o Golden em dois níveis: ouro (humano) e prata (só o juiz Opus).

Lê:
  data/golden/golden_piloto_v0.jsonl   — os 10 assinados por humano (ouro)
  data/golden/prata_juiz_opus.jsonl    — veredictos do Opus nos demais candidatos

Grava:
  data/golden/golden_v0.jsonl              — ouro + prata aceita, campo `nivel` em cada par
  data/golden/prata_fila_revisao.jsonl     — dúvida e rejeita do Opus, para o humano decidir
  data/golden/prata_amostra_revisao.jsonl  — amostra aleatória (semente fixa) da prata aceita,
                                             estratificada por tipo, para medir a taxa de erro

Não mexe em golden_piloto_v0.jsonl. Prata não tem `revisado_por`.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/montar_golden_dois_niveis.py [--amostra 20]
"""

from __future__ import annotations

import argparse
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

from tcu_pactum.schema import ItemGolden

RAIZ = Path(__file__).resolve().parents[1]
GOLDEN = RAIZ / "data" / "golden"
OURO = GOLDEN / "golden_piloto_v0.jsonl"
PRATA = GOLDEN / "prata_juiz_opus.jsonl"
SAIDA = GOLDEN / "golden_v0.jsonl"
FILA = GOLDEN / "prata_fila_revisao.jsonl"
AMOSTRA = GOLDEN / "prata_amostra_revisao.jsonl"
SEMENTE = 20261220

NOTA_PRATA = (
    "Nível prata: triagem automática pelo juiz Claude Opus 4.5 (API), sem revisão humana. "
    "O juiz também avalia as respostas dos modelos; não use a prata como única base de conclusão."
)


def ler(caminho: Path) -> list[dict]:
    return [json.loads(x) for x in caminho.read_text(encoding="utf-8").splitlines() if x.strip()]


def escrever(caminho: Path, itens: list[dict]) -> None:
    with caminho.open("w", encoding="utf-8") as f:
        for item in itens:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")


def amostra_estratificada(itens: list[dict], n: int) -> list[dict]:
    por_tipo: dict[str, list[dict]] = defaultdict(list)
    for item in itens:
        por_tipo[item["tipo"]].append(item)
    rng = random.Random(SEMENTE)
    total = len(itens)
    saida: list[dict] = []
    for tipo in sorted(por_tipo):
        grupo = sorted(por_tipo[tipo], key=lambda i: i["id"])
        cota = max(1, round(n * len(grupo) / total)) if total else 0
        saida.extend(rng.sample(grupo, min(cota, len(grupo))))
    return sorted(saida, key=lambda i: i["id"])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--amostra", type=int, default=20, help="tamanho da amostra de prata")
    args = parser.parse_args()

    ouro = [ItemGolden.model_validate({**x, "nivel": "ouro"}) for x in ler(OURO)]
    julgados = [r for r in ler(PRATA) if r.get("juiz", {}).get("veredicto") != "erro"]
    ids_ouro = {i.id for i in ouro}
    por_veredicto: dict[str, list[dict]] = defaultdict(list)
    for r in julgados:
        if r["id"] not in ids_ouro:
            por_veredicto[r["juiz"]["veredicto"]].append(r)

    prata: list[ItemGolden] = []
    for r in sorted(por_veredicto["aceita"], key=lambda x: x["id"]):
        prata.append(
            ItemGolden.model_validate(
                {
                    "id": r["id"],
                    "pergunta": r["pergunta"],
                    "resposta_referencia": r["resposta_referencia"],
                    "acordaos_suporte": r["acordaos_suporte"],
                    "tipo": r["tipo"],
                    "enunciado_origem": r.get("enunciado_origem"),
                    "revisado_por": [],
                    "observacoes": f"{NOTA_PRATA} Nota do juiz: {r['juiz'].get('nota')}.",
                    "nivel": "prata",
                }
            )
        )

    todos = ouro + prata
    escrever(SAIDA, [i.model_dump(mode="json") for i in todos])

    fila = [
        {**r, "motivo_fila": r["juiz"]["veredicto"]}
        for v in ("duvida", "rejeita")
        for r in sorted(por_veredicto[v], key=lambda x: x["id"])
    ]
    escrever(FILA, fila)

    prata_dicts = [i.model_dump(mode="json") for i in prata]
    amostra = amostra_estratificada(prata_dicts, args.amostra)
    escrever(AMOSTRA, amostra)

    erros = sum(1 for r in ler(PRATA) if r.get("juiz", {}).get("veredicto") == "erro")
    print(f"ouro={len(ouro)} prata={len(prata)} total={len(todos)}")
    print(f"por_nivel_e_tipo={dict(Counter((i.nivel, str(i.tipo)) for i in todos))}")
    print(f"veredictos={ {k: len(v) for k, v in por_veredicto.items()} } erros_do_juiz={erros}")
    print(f"fila_revisao={len(fila)} (dúvida primeiro) amostra_prata={len(amostra)}")
    print(f"gravou {SAIDA.name}, {FILA.name}, {AMOSTRA.name}")


if __name__ == "__main__":
    main()
