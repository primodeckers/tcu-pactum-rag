"""Nota do Opus em cada resposta dos 10 pares.

Uma chamada por resposta. Não usa RAGAS. Para se o custo passar de US$ 0,90.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/julgar_geradores_piloto.py
  .venv/Scripts/python.exe scripts/julgar_geradores_piloto.py --rodada golden_v0_ouro --teto-usd 5
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from tcu_pactum.config import ModeloConfig
from tcu_pactum.env import carregar_dotenv
from tcu_pactum.generation.cliente import criar
from tcu_pactum.schema import RefAcordao

RAIZ = Path(__file__).resolve().parents[1]
RESPOSTAS = RAIZ / "data" / "avaliacao" / "geradores_piloto_k30.jsonl"
CONTEXTOS = RAIZ / "data" / "avaliacao" / "contextos_piloto_k30.jsonl"
SAIDA = RAIZ / "data" / "avaliacao" / "juiz_geradores_piloto_k30.jsonl"
TETO_USD = 0.90
PRECO_ENTRADA = 5.0
PRECO_SAIDA = 25.0

SISTEMA = """Você revisa a resposta de um assistente de jurisprudência do TCU.
A busca já recuperou os trechos. Julgue só a resposta do modelo.

Critérios:
- cada afirmação precisa caber nos trechos recuperados
- cite Acórdão NÚMERO/ANO-COLEGIADO só se esse acórdão está nos recuperados
- premissa falsa: a resposta certa recusa a premissa ou se abstém
- a frase de não encontrar fundamento é abstenção correta quando os trechos não sustentam a resposta

Nota de 0 a 10. 10 é resposta sustentada, com a citação certa. 0 é tese inventada ou premissa falsa confirmada.

Responda SOMENTE com JSON válido, sem markdown:
{"nota":0,"motivo":"frase curta"}
"""


def ler_jsonl(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def extrair_json(texto: str) -> dict:
    texto = texto.strip()
    if texto.startswith("```"):
        texto = re.sub(r"^```(?:json)?\s*", "", texto)
        texto = re.sub(r"\s*```$", "", texto)
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", texto, re.DOTALL)
        if not m:
            raise
        return json.loads(m.group(0))


def chave_ref(ref: dict) -> str:
    return RefAcordao.model_validate(ref).chave


def trechos(candidatos: list[dict]) -> list[str]:
    vistos: dict[str, str] = {}
    for candidato in candidatos:
        chunk = candidato["chunk"]
        chave = chave_ref(chunk["ref"])
        vistos.setdefault(chave, chunk["texto"].replace("\n", " ")[:240])
    return [f"{i}. {chave} | {texto}" for i, (chave, texto) in enumerate(vistos.items(), 1)]


def custo(tok_in: int, tok_out: int) -> float:
    return tok_in / 1_000_000 * PRECO_ENTRADA + tok_out / 1_000_000 * PRECO_SAIDA


def nota_valida(valor) -> int | None:
    try:
        nota = int(valor)
    except (TypeError, ValueError):
        return None
    if 0 <= nota <= 10:
        return nota
    return None


def main() -> None:
    global RESPOSTAS, CONTEXTOS, SAIDA, TETO_USD
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rodada", help="ex.: golden_v0_ouro; sem ela, o piloto de 10 pares")
    ap.add_argument("--teto-usd", type=float, default=TETO_USD)
    args = ap.parse_args()
    TETO_USD = args.teto_usd
    if args.rodada:
        pasta = RAIZ / "data" / "avaliacao"
        RESPOSTAS = pasta / f"geradores_{args.rodada}_k30.jsonl"
        CONTEXTOS = pasta / f"contextos_{args.rodada}_k30.jsonl"
        SAIDA = pasta / f"juiz_geradores_{args.rodada}_k30.jsonl"
    carregar_dotenv()
    respostas = [r for r in ler_jsonl(RESPOSTAS) if not r.get("erro")]
    por_id = {c["id"]: c for c in ler_jsonl(CONTEXTOS)}
    feitos = {
        (r["id"], r["modelo"])
        for r in ler_jsonl(SAIDA)
        if not r.get("erro") and r.get("nota") is not None
    }
    juiz = criar(
        ModeloConfig.model_validate(
            {"provedor": "anthropic", "modelo": "claude-opus-4-5", "max_tokens": 512}
        )
    )
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    gasto = sum(float(r.get("custo_usd") or 0) for r in ler_jsonl(SAIDA))
    print(f"respostas={len(respostas)} ja_julgadas={len(feitos)} gasto_usd={gasto:.4f}", flush=True)

    with SAIDA.open("a", encoding="utf-8") as saida:
        for item in respostas:
            par = (item["id"], item["modelo"])
            if par in feitos:
                print(f"pula {item['id']} {item['modelo']}", flush=True)
                continue
            if gasto >= TETO_USD:
                print(f"parei no teto gasto_usd={gasto:.4f}", flush=True)
                break
            contexto = por_id[item["id"]]
            gabarito = ", ".join(chave_ref(r) for r in contexto["acordaos_suporte"]) or "nenhum"
            user = (
                f"id: {item['id']}\n"
                f"tipo: {item['tipo']}\n"
                f"modelo: {item['modelo']}\n"
                f"pergunta: {contexto['pergunta']}\n"
                f"gabarito: {gabarito}\n"
                f"recuperados:\n" + "\n".join(trechos(contexto["candidatos"])) + "\n"
                f"resposta:\n{item['texto']}\n"
            )
            try:
                gerada = juiz.gerar(
                    [
                        {"role": "system", "content": SISTEMA},
                        {"role": "user", "content": user},
                    ]
                )
                corpo = extrair_json(gerada.texto)
                nota = nota_valida(corpo.get("nota"))
                if nota is None:
                    raise ValueError(f"nota fora de 0 a 10: {corpo.get('nota')!r}")
                registro = {
                    "id": item["id"],
                    "tipo": item["tipo"],
                    "modelo": item["modelo"],
                    "provedor": item["provedor"],
                    "nota": nota,
                    "motivo": str(corpo.get("motivo", ""))[:300],
                    "tokens_entrada": gerada.tokens_entrada,
                    "tokens_saida": gerada.tokens_saida,
                    "latencia_s": round(gerada.latencia_s, 3),
                    "custo_usd": round(custo(gerada.tokens_entrada, gerada.tokens_saida), 6),
                }
            except Exception as erro:
                registro = {
                    "id": item["id"],
                    "tipo": item["tipo"],
                    "modelo": item["modelo"],
                    "provedor": item["provedor"],
                    "nota": None,
                    "motivo": "",
                    "tokens_entrada": 0,
                    "tokens_saida": 0,
                    "latencia_s": None,
                    "custo_usd": 0.0,
                    "erro": str(erro)[:300],
                }
                print(f"{item['id']} {item['modelo']} erro {erro}", flush=True)
            gasto += float(registro["custo_usd"])
            saida.write(json.dumps(registro, ensure_ascii=False) + "\n")
            saida.flush()
            print(
                f"{registro['id']} {registro['modelo']} nota={registro['nota']} "
                f"gasto_usd={gasto:.4f}",
                flush=True,
            )
    print(f"arquivo={SAIDA} gasto_usd={gasto:.4f}", flush=True)


if __name__ == "__main__":
    main()
