"""Revisão humana dos pares que o juiz marcou como dúvida.

Um comando para os três revisores. Não publica Golden e não altera
piloto_revisao_humana.jsonl.

Uso (na raiz, PowerShell, sem aspas no nome):
  .venv\\Scripts\\python.exe scripts\\revisar_golden.py --revisor Rene
  .venv\\Scripts\\python.exe scripts\\revisar_golden.py --revisor Alexandre
  .venv\\Scripts\\python.exe scripts\\revisar_golden.py --revisor Elisangela
  .venv\\Scripts\\python.exe scripts\\revisar_golden.py --resumo
"""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
JUIZ = RAIZ / "data" / "golden" / "piloto_juiz_revalidacao_k30.jsonl"
SAIDA = RAIZ / "data" / "golden" / "revisao_k30.jsonl"

REVISORES = {
    "rene": "Renê Estevam Deckers",
    "renê": "Renê Estevam Deckers",
    "alexandre": "Alexandre Ferreira Ponte",
    "elisangela": "Elisangela Osório",
    "elisângela": "Elisangela Osório",
}


def ler_jsonl(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def canonico(partes: list[str]) -> str:
    texto = " ".join(partes).strip()
    chave = texto.casefold()
    if chave in REVISORES:
        return REVISORES[chave]
    conhecidos = set(REVISORES.values())
    if texto in conhecidos:
        return texto
    raise SystemExit(
        "revisor deve ser Rene, Alexandre ou Elisangela "
        f"(recebi {texto!r})"
    )


def duvidosos(registros: list[dict]) -> list[dict]:
    return [r for r in registros if r.get("juiz", {}).get("veredicto") == "duvida"]


def decidir(reviews: list[dict], item_id: str, revisor: str, decisao: str) -> list[dict]:
    resto = [r for r in reviews if not (r["id"] == item_id and r["revisor"] == revisor)]
    resto.append(
        {
            "id": item_id,
            "revisor": revisor,
            "decisao": decisao,
            "em": date.today().isoformat(),
        }
    )
    return resto


def gravar(reviews: list[dict]) -> None:
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in reviews),
        encoding="utf-8",
    )


def resumo(itens: list[dict], reviews: list[dict]) -> list[str]:
    por_id: dict[str, dict[str, str]] = {}
    for r in reviews:
        por_id.setdefault(r["id"], {})[r["revisor"]] = r["decisao"]
    linhas = []
    for item in itens:
        votos = por_id.get(item["id"], {})
        valores = list(votos.values())
        if not valores:
            estado = "sem revisão"
        elif len(set(valores)) == 1 and len(valores) >= 2:
            estado = f"consenso {valores[0]}"
        elif len(set(valores)) > 1:
            estado = "divergência"
        else:
            estado = "revisão parcial"
        quem = ", ".join(f"{nome}={voto}" for nome, voto in votos.items()) or "—"
        linhas.append(f"{item['id']}: {estado} ({quem})")
    return linhas


def mostrar(item: dict, indice: int, total: int) -> None:
    print(f"\n[{indice}/{total}] {item['id']}  tipo={item.get('tipo')}")
    print(f"Pergunta: {item.get('pergunta')}")
    print(f"Resposta: {item.get('resposta_referencia')}")
    print(f"Juiz: {item.get('juiz', {}).get('motivo', '')}")
    print("Candidatos recuperados:")
    for i, bloco in enumerate(item.get("recuperados") or [], 1):
        marca = " gabarito" if bloco.get("no_gabarito") else ""
        print(f"  {i}. {bloco.get('chave')}{marca}")
        print(f"     {bloco.get('trecho', '')}")


def revisar(revisor: str) -> None:
    itens = duvidosos(ler_jsonl(JUIZ))
    if not JUIZ.exists():
        raise SystemExit(f"falta {JUIZ.name}; rode scripts/rejulgar_piloto_k30.py antes")
    if not itens:
        print("O juiz não marcou dúvida nesta rodada. Nada a revisar.")
        return
    reviews = ler_jsonl(SAIDA)
    feitos = {r["id"] for r in reviews if r["revisor"] == revisor}
    fila = [item for item in itens if item["id"] not in feitos]
    if not fila:
        print(f"{revisor} já revisou os {len(itens)} duvidosos.")
        return
    print(f"{revisor}: {len(fila)} par(es) duvidoso(s). Comandos: aprovar, rejeitar, pular, sair.")
    for i, item in enumerate(fila, 1):
        mostrar(item, i, len(fila))
        while True:
            cmd = input("> ").strip().casefold()
            if cmd in {"aprovar", "a"}:
                reviews = decidir(reviews, item["id"], revisor, "aprovar")
                gravar(reviews)
                print(f"registrado aprovar por {revisor}")
                break
            if cmd in {"rejeitar", "r"}:
                reviews = decidir(reviews, item["id"], revisor, "rejeitar")
                gravar(reviews)
                print(f"registrado rejeitar por {revisor}")
                break
            if cmd in {"pular", "p"}:
                break
            if cmd in {"sair", "s"}:
                return
            print("use aprovar, rejeitar, pular ou sair")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--revisor", nargs="+")
    parser.add_argument("--resumo", action="store_true")
    args = parser.parse_args()
    itens = duvidosos(ler_jsonl(JUIZ)) if JUIZ.exists() else []
    if args.resumo:
        if not JUIZ.exists():
            raise SystemExit(f"falta {JUIZ.name}")
        for linha in resumo(itens, ler_jsonl(SAIDA)):
            print(linha)
        if not itens:
            print("nenhuma dúvida do juiz nesta rodada")
        return
    if not args.revisor:
        raise SystemExit("informe --revisor Rene, Alexandre ou Elisangela, ou --resumo")
    revisar(canonico(args.revisor))


if __name__ == "__main__":
    main()
