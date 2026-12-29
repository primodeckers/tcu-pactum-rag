"""Prepara a conferência dos pares `sem_respaldo` da prata contra os 30 chunks da busca.

Roda a busca de produção (só leitura, não altera o índice nem a configuração) nas perguntas
dos pares `sem_respaldo` que ainda estão na prata e grava, por par, os 30 chunks recuperados.
Gera também um roteiro em markdown com a pergunta e os primeiros trechos, para o revisor
decidir: ficar (a base não responde), virar `busca_direta` (responde) ou sair (ambíguo).
Não decide nada e não altera o `golden_v0.jsonl`.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/preparar_conferencia_sem_respaldo.py
Grava data/golden/sem_respaldo_contextos.jsonl e docs/CONFERENCIA_SEM_RESPALDO.md.
"""

from __future__ import annotations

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
    pares = sorted(
        (g for g in ler(GOLDEN) if g["nivel"] == "prata" and g["id"].startswith("sem_respaldo")),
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

    SAIDA_JSONL.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in registros), encoding="utf-8"
    )

    md = [
        "# Conferência dos `sem_respaldo` (prata)",
        "",
        f"Roteiro gerado pelo `scripts/preparar_conferencia_sem_respaldo.py`: busca de produção, K = {k}. "
        f"Os {k} chunks de cada par estão em `data/golden/sem_respaldo_contextos.jsonl`. "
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
    SAIDA_MD.write_text("\n".join(md), encoding="utf-8", newline="")
    print(f"gravou {SAIDA_JSONL.name} e {SAIDA_MD.name}")


if __name__ == "__main__":
    main()
