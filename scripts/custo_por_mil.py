"""Custo por mil consultas dos geradores, a partir dos tokens e da latência medidos.

O `custo_usd` gravado nas respostas é 0.0 (os clientes não calculam preço), então o custo vem
daqui: tokens médios medidos x preço que você informa. O repositório NÃO traz preços, porque
preço de API muda; confira na página do provedor no dia e informe em dólares por 1 milhão de tokens.
Para os modelos locais o custo é energia: latência média x potência da GPU x tarifa.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/custo_por_mil.py \\
      --preco gpt-5.2=ENTRADA:SAIDA --preco sabia-4=ENTRADA:SAIDA \\
      --watts 350 --tarifa-kwh 0.90 --dolar 5.50
Sem --preco, mostra só os tokens e a energia dos locais.
"""

from __future__ import annotations

import argparse
import json
import statistics as st
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ARQUIVO = RAIZ / "data" / "avaliacao" / "geradores_golden_v0_ouro_k30.jsonl"
LOCAIS = {"qwen3:14b", "gemma3:12b"}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--preco", action="append", default=[], help="modelo=ENTRADA:SAIDA (US$ por 1M tokens)")
    ap.add_argument("--watts", type=float, help="potência média da GPU durante a geração, em watts")
    ap.add_argument("--tarifa-kwh", type=float, help="tarifa de energia, em R$ por kWh")
    ap.add_argument("--dolar", type=float, default=5.50, help="R$ por US$ (padrão 5,50; confira)")
    args = ap.parse_args()

    precos = {}
    for p in args.preco:
        modelo, valor = p.split("=")
        ent, sai = valor.split(":")
        precos[modelo] = (float(ent), float(sai))

    por_modelo = defaultdict(list)
    for linha in ARQUIVO.read_text(encoding="utf-8").splitlines():
        if linha.strip():
            r = json.loads(linha)
            if not r.get("erro"):
                por_modelo[r["modelo"]].append(r)

    print("modelo | n | tokens entrada | tokens saída | latência s | US$ por mil consultas")
    for modelo, v in por_modelo.items():
        ent = st.mean(x["tokens_entrada"] for x in v)
        sai = st.mean(x["tokens_saida"] for x in v)
        lat = st.mean(x["latencia_s"] for x in v)
        custo = "—"
        if modelo in precos:
            pe, ps = precos[modelo]
            custo = f"{1000 * (ent * pe + sai * ps) / 1e6:.2f}"
        elif modelo in LOCAIS and args.watts and args.tarifa_kwh:
            kwh = args.watts * lat / 3600 / 1000
            custo = f"{1000 * kwh * args.tarifa_kwh / args.dolar:.2f} (só energia)"
        print(f"{modelo} | {len(v)} | {ent:.0f} | {sai:.0f} | {lat:.1f} | {custo}")


if __name__ == "__main__":
    main()
