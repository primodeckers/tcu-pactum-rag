"""Prepara a conferência dos pares `sem_respaldo` da prata contra os 30 chunks da busca.

Roda a busca de produção (só leitura, não altera o índice nem a configuração) nas perguntas
dos pares `sem_respaldo` que ainda estão na prata e grava, por par, os 30 chunks recuperados.
Gera também um roteiro em markdown com a pergunta e os primeiros trechos, para o revisor
decidir: ficar (a base não responde), virar `busca_direta` (responde) ou sair (ambíguo).
Não decide nada e não altera o `golden_v0.jsonl`.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/preparar_conferencia_sem_respaldo.py
  .venv/Scripts/python.exe scripts/preparar_conferencia_sem_respaldo.py --ids 005,007,014,015
Sem argumento, confere os da prata e grava data/golden/sem_respaldo_contextos.jsonl e
docs/CONFERENCIA_SEM_RESPALDO.md. Com --ids (números dos sem_respaldo), confere só esses, em
geral os que já estão no ouro e foram assinados sem a conferência, e grava
sem_respaldo_ouro_contextos.jsonl e CONFERENCIA_SEM_RESPALDO_OURO.md.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from tcu_pactum.config import carregar
from tcu_pactum.pipeline import carregar_buscador, filtros_da_consulta

RAIZ = Path(__file__).resolve().parents[1]
GOLDEN = RAIZ / "data" / "golden" / "golden_v0.jsonl"
SAIDA_JSONL = RAIZ / "data" / "golden" / "sem_respaldo_contextos.jsonl"
SAIDA_MD = RAIZ / "docs" / "CONFERENCIA_SEM_RESPALDO.md"
TRECHOS_NO_ROTEIRO = 6
CARACTERES = 700


def ler(caminho: Path) -> list[dict]:
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def compacto(texto: str) -> str:
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto if len(texto) <= CARACTERES else texto[: CARACTERES - 1].rstrip() + "…"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ids", help="números dos sem_respaldo a conferir, separados por vírgula")
    args = ap.parse_args()
    escolhidos = {f"sem_respaldo-{n.strip()}" for n in args.ids.split(",")} if args.ids else None
    nivel = "ouro" if escolhidos else "prata"
    saida_jsonl = SAIDA_JSONL.with_name("sem_respaldo_ouro_contextos.jsonl") if escolhidos else SAIDA_JSONL
    saida_md = SAIDA_MD.with_name("CONFERENCIA_SEM_RESPALDO_OURO.md") if escolhidos else SAIDA_MD
    pares = sorted(
        (
            g
            for g in ler(GOLDEN)
            if g["id"].startswith("sem_respaldo")
            and (g["id"] in escolhidos if escolhidos else g["nivel"] == "prata")
        ),
        key=lambda g: g["id"],
    )
    cfg = carregar(RAIZ / "configs" / "exemplo_estagio1.yaml")
    buscador = carregar_buscador(cfg, RAIZ)
    k = cfg.recuperacao.k

    registros = []
    for n, par in enumerate(pares, start=1):
        filtros = filtros_da_consulta(cfg.recuperacao, par["pergunta"])
        candidatos = buscador.buscar(par["pergunta"], k, filtros)
        registros.append(
            {
                "id": par["id"],
                "pergunta": par["pergunta"],
                "k": k,
                "candidatos": [c.model_dump(mode="json") for c in candidatos],
            }
        )
        print(f"{n}/{len(pares)} {par['id']}: {len(candidatos)} chunks", flush=True)

    saida_jsonl.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in registros), encoding="utf-8"
    )

    md = [
        f"# Conferência dos `sem_respaldo` ({'ouro, assinados antes da conferência' if escolhidos else 'prata'})",
        "",
        f"Roteiro gerado pelo `scripts/preparar_conferencia_sem_respaldo.py`: busca de produção, K = {k}. "
        f"Os {k} chunks de cada par estão em `data/golden/{saida_jsonl.name}`. "
        "Aqui só os primeiros trechos.",
        "",
        "**Decisão por par** (a resposta de referência hoje é a abstenção fixa):",
        "",
        "- **ficar:** nenhum trecho responde à pergunta;",
        "- **virar `busca_direta`:** os trechos respondem, e então escrever a resposta e o gabarito;",
        "- **sair:** a pergunta é ambígua ou os trechos respondem só em parte.",
        "",
        "Marque cada par na linha `Decisão:`. Quem assina a revisão é você.",
        "",
    ]
    for r in registros:
        md += [f"## {r['id']}", "", f"**Pergunta:** {r['pergunta']}", ""]
        acordaos = []
        for c in r["candidatos"]:
            ref = c["chunk"]["ref"]
            chave = f"{ref['numero']}/{ref['ano']}-{ref['colegiado']}"
            if chave not in acordaos:
                acordaos.append(chave)
        md += [f"**Acórdãos nos {k}** (ordem da busca): " + ", ".join(acordaos[:12]) + (" …" if len(acordaos) > 12 else ""), ""]
        for pos, c in enumerate(r["candidatos"][:TRECHOS_NO_ROTEIRO], start=1):
            ref = c["chunk"]["ref"]
            md += [
                f"**{pos}. {ref['numero']}/{ref['ano']}-{ref['colegiado']}**",
                "",
                f"> {compacto(c['chunk']['texto'])}",
                "",
            ]
        md += ["Decisão: ____  Observação: ____", ""]
    saida_md.write_text("\n".join(md), encoding="utf-8", newline="")
    print(f"gravou {saida_jsonl.name} e {saida_md.name}")


if __name__ == "__main__":
    main()
