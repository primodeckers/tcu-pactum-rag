"""Monta o Golden em dois níveis: ouro (humano) e prata (só o juiz Opus).

Lê:
  data/golden/golden_piloto_v0.jsonl   — os 10 assinados por humano (ouro)
  data/golden/prata_juiz_opus.jsonl    — veredictos do Opus nos demais candidatos
  data/golden/prata_revisao_humana.jsonl — decisões humanas na fila e na prata (opcional)

Grava:
  data/golden/golden_v0.jsonl              — ouro + prata aceita, campo `nivel` em cada par
  data/golden/prata_fila_revisao.jsonl     — dúvida e rejeita do Opus, para o humano decidir
  data/golden/prata_amostra_revisao.jsonl  — amostra aleatória (semente fixa) da prata aceita,
                                             estratificada por tipo, para medir a taxa de erro

Par com decisão humana manter ou editar vira ouro (com as edições); rejeitar sai do Golden.
A amostra só é sorteada se o arquivo não existir, para não mudar a amostra já em revisão
(use --nova-amostra para sortear de novo). Não mexe em golden_piloto_v0.jsonl.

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
REVISAO = GOLDEN / "prata_revisao_humana.jsonl"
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


def item_revisado(base: dict, rev: dict) -> ItemGolden:
    obs = f"Revisão humana: {rev['decisao']}."
    if rev.get("observacoes"):
        obs += f" {rev['observacoes']}"
    return ItemGolden.model_validate(
        {
            "id": base["id"],
            "pergunta": rev.get("pergunta_final") or base["pergunta"],
            "resposta_referencia": rev.get("resposta_final") or base["resposta_referencia"],
            "acordaos_suporte": rev.get("acordaos_suporte_final") or base["acordaos_suporte"],
            "tipo": rev.get("tipo_final") or base["tipo"],
            "enunciado_origem": base.get("enunciado_origem"),
            "revisado_por": rev["revisado_por"],
            "observacoes": obs,
            "nivel": "ouro",
        }
    )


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
    parser.add_argument("--nova-amostra", action="store_true", help="sorteia a amostra de novo")
    args = parser.parse_args()

    ouro = [ItemGolden.model_validate({**x, "nivel": "ouro"}) for x in ler(OURO)]
    julgados = [r for r in ler(PRATA) if r.get("juiz", {}).get("veredicto") != "erro"]
    ids_ouro = {i.id for i in ouro}
    por_veredicto: dict[str, list[dict]] = defaultdict(list)
    for r in julgados:
        if r["id"] not in ids_ouro:
            por_veredicto[r["juiz"]["veredicto"]].append(r)

    revisoes = {r["id"]: r for r in ler(REVISAO)} if REVISAO.exists() else {}
    promovidos: list[ItemGolden] = []
    rejeitados_humano = 0
    for r in sorted(julgados, key=lambda x: x["id"]):
        rev = revisoes.get(r["id"])
        if rev is None or r["id"] in ids_ouro:
            continue
        if rev["decisao"] == "rejeitar":
            rejeitados_humano += 1
        else:
            promovidos.append(item_revisado(r, rev))

    prata_base: list[dict] = []
    prata: list[ItemGolden] = []
    for r in sorted(por_veredicto["aceita"], key=lambda x: x["id"]):
        prata_base.append(r)
        if r["id"] in revisoes:
            continue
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

    todos = ouro + promovidos + prata
    escrever(SAIDA, [i.model_dump(mode="json") for i in todos])

    fila = [
        {**r, "motivo_fila": r["juiz"]["veredicto"]}
        for v in ("duvida", "rejeita")
        for r in sorted(por_veredicto[v], key=lambda x: x["id"])
    ]
    escrever(FILA, fila)

    if args.nova_amostra or not AMOSTRA.exists():
        amostra = amostra_estratificada(prata_base, args.amostra)
        escrever(AMOSTRA, amostra)
    else:
        amostra = ler(AMOSTRA)

    erros = sum(1 for r in ler(PRATA) if r.get("juiz", {}).get("veredicto") == "erro")
    print(
        f"ouro={len(ouro) + len(promovidos)} (piloto {len(ouro)} + revisão {len(promovidos)}) "
        f"prata={len(prata)} total={len(todos)} rejeitados_na_revisao={rejeitados_humano}"
    )
    print(f"por_nivel_e_tipo={dict(Counter((i.nivel, str(i.tipo)) for i in todos))}")
    print(f"veredictos={ {k: len(v) for k, v in por_veredicto.items()} } erros_do_juiz={erros}")
    revisados_amostra = sum(1 for a in amostra if a["id"] in revisoes)
    print(
        f"fila_revisao={len(fila)} (revisados {sum(1 for f in fila if f['id'] in revisoes)}) "
        f"amostra_prata={len(amostra)} (revisados {revisados_amostra})"
    )
    print(f"gravou {SAIDA.name}, {FILA.name}, {AMOSTRA.name}")


if __name__ == "__main__":
    main()
