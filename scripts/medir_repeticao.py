"""Mede quanto as respostas dos modelos locais mudam ao repetir a geração.

Os geradores rodam com temperatura 0. Em vez de repetir tudo e julgar de novo (custo de API sem
informação nova se quase nada muda), gera cada resposta uma segunda vez, com o mesmo contexto
gravado, e compara com a primeira. Não chama o juiz nem API: só o Ollama local.
Grava data/avaliacao/repeticao_locais_golden_v0_ouro_k30.jsonl e imprime o resumo.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/medir_repeticao.py
"""

from __future__ import annotations

import difflib
import json
import sys
from pathlib import Path

from tcu_pactum.config import ModeloConfig
from tcu_pactum.env import carregar_dotenv
from tcu_pactum.generation.cliente import criar
from tcu_pactum.generation.prompts import montar_mensagens
from tcu_pactum.schema import Candidato

RAIZ = Path(__file__).resolve().parents[1]
AV = RAIZ / "data" / "avaliacao"
SAIDA = AV / "repeticao_locais_golden_v0_ouro_k30.jsonl"
MODELOS = ("qwen3:14b", "gemma3:12b")


def ler(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    carregar_dotenv()
    contextos = {c["id"]: c for c in ler(AV / "contextos_golden_v0_ouro_k30.jsonl")}
    antigas = {(g["id"], g["modelo"]): g for g in ler(AV / "geradores_golden_v0_ouro_k30.jsonl")}
    feitos = {(r["id"], r["modelo"]) for r in ler(SAIDA)}
    for modelo in MODELOS:
        gerador = criar(ModeloConfig(provedor="ollama", modelo=modelo, num_ctx=32768))
        for pid in sorted(contextos):
            if (pid, modelo) in feitos or (pid, modelo) not in antigas:
                continue
            c = contextos[pid]
            nova = gerador.gerar(
                montar_mensagens(c["pergunta"], [Candidato.model_validate(x) for x in c["candidatos"]])
            )
            velha = antigas[(pid, modelo)]["texto"]
            reg = {
                "id": pid,
                "modelo": modelo,
                "igual": nova.texto == velha,
                "semelhanca": round(difflib.SequenceMatcher(None, velha, nova.texto).ratio(), 4),
                "tokens_entrada": nova.tokens_entrada,
                "texto_repetido": nova.texto,
            }
            with SAIDA.open("a", encoding="utf-8") as f:
                f.write(json.dumps(reg, ensure_ascii=False) + "\n")
            print(f"{modelo} {pid} {'igual' if reg['igual'] else 'diferente'} {reg['semelhanca']}", flush=True)
    for modelo in MODELOS:
        r = [x for x in ler(SAIDA) if x["modelo"] == modelo]
        if r:
            iguais = sum(x["igual"] for x in r)
            print(f"RESUMO {modelo}: {iguais}/{len(r)} idênticas; semelhança mínima {min(x['semelhanca'] for x in r)}")


if __name__ == "__main__":
    main()
