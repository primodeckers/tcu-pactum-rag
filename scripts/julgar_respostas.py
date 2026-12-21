"""Nota de 0 a 10 em cada resposta dos geradores, com um juiz LLM escolhido.

Corrige o desenho de scripts/julgar_geradores_piloto.py:
- o juiz não vê qual modelo respondeu (evita favorecer o próprio texto);
- o juiz lê os chunks inteiros dos acórdãos que a resposta cita e dos que estão
  no gabarito, entre os 30 recuperados; dos demais recuperados vê só a chave.
  O script antigo mostrava 240 caracteres do primeiro chunk de cada acórdão.

Grava em data/avaliacao/juiz_<juiz>_<rodada>_k30.jsonl. Retoma de onde parou e
para no teto de custo. Preço por milhão de tokens vem dos argumentos.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/julgar_respostas.py --rodada piloto \\
      --juiz openai:gpt-6.3-astra --esforco low --preco 8 40 --limite 10
  .venv/Scripts/python.exe scripts/julgar_respostas.py --rodada golden_v0_ouro \\
      --juiz openai:gpt-6.3-astra --esforco low --preco 8 40 --teto-usd 40
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from tcu_pactum.citacoes import extrair_citacoes
from tcu_pactum.config import ModeloConfig
from tcu_pactum.env import carregar_dotenv
from tcu_pactum.generation.cliente import criar
from tcu_pactum.schema import RefAcordao

RAIZ = Path(__file__).resolve().parents[1]
PASTA = RAIZ / "data" / "avaliacao"

SISTEMA = """Você revisa a resposta de um assistente de jurisprudência do TCU.
A busca já recuperou os trechos. Julgue só a resposta.

Você recebe:
- a pergunta, o tipo e os acórdãos do gabarito;
- a lista de todos os acórdãos recuperados (só as chaves);
- o texto completo dos trechos recuperados dos acórdãos que a resposta cita e dos que \
estão no gabarito. Acórdão citado que não aparece na lista de recuperados não estava \
no contexto do assistente.

Critérios:
- cada afirmação precisa caber nos trechos recuperados; leia o trecho inteiro antes de \
concluir que algo não está lá
- cite Acórdão NÚMERO/ANO-COLEGIADO só se esse acórdão está entre os recuperados
- atribuir a um acórdão uma tese que o trecho dele não sustenta é erro grave
- premissa falsa: a resposta certa recusa a premissa ou se abstém
- a frase de não encontrar fundamento é abstenção correta quando os trechos não \
sustentam a resposta, e é erro quando sustentam

Nota de 0 a 10. 10 é resposta sustentada, com a citação certa. 0 é tese inventada ou \
premissa falsa confirmada.

Responda SOMENTE com JSON válido, sem markdown:
{"nota":0,"motivo":"frase curta"}
"""


def ler_jsonl(caminho: Path) -> list[dict]:
    if not caminho.exists():
        return []
    return [
        json.loads(linha)
        for linha in caminho.read_text(encoding="utf-8").splitlines()
        if linha.strip()
    ]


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


def nota_valida(valor) -> int | None:
    try:
        nota = int(valor)
    except (TypeError, ValueError):
        return None
    return nota if 0 <= nota <= 10 else None


def mesmo_acordao(ref: RefAcordao, outro: RefAcordao) -> bool:
    """Número e ano; colegiado só conta quando os dois têm."""
    if ref.numero != outro.numero or ref.ano != outro.ano:
        return False
    return ref.colegiado is None or outro.colegiado is None or ref.colegiado == outro.colegiado


def montar_usuario(item: dict, contexto: dict) -> str:
    """Pergunta, gabarito, chaves recuperadas e chunks inteiros dos acórdãos em jogo."""
    gabarito = [RefAcordao.model_validate(r) for r in contexto["acordaos_suporte"]]
    citadas = extrair_citacoes(item["texto"])
    alvo = list(gabarito) + list(citadas)
    chaves: list[str] = []
    trechos: list[str] = []
    for posicao, candidato in enumerate(contexto["candidatos"], start=1):
        ref = RefAcordao.model_validate(candidato["chunk"]["ref"])
        if ref.chave not in chaves:
            chaves.append(ref.chave)
        if any(mesmo_acordao(ref, a) for a in alvo):
            secao = candidato["chunk"].get("secao") or ""
            trechos.append(f"[{posicao}] {ref.chave} {secao}\n{candidato['chunk']['texto']}")
    return (
        f"pergunta: {contexto['pergunta']}\n"
        f"tipo: {item['tipo']}\n"
        f"gabarito: {', '.join(g.chave for g in gabarito) or 'nenhum'}\n"
        f"acórdãos recuperados ({len(chaves)}): {', '.join(chaves)}\n\n"
        "trechos completos dos acórdãos citados e do gabarito:\n"
        + ("\n\n".join(trechos) if trechos else "(nenhum entre os recuperados)")
        + f"\n\nresposta:\n{item['texto']}\n"
    )


def arquivos(rodada: str) -> tuple[Path, dict[str, Path]]:
    """Respostas e o arquivo de contexto de cada modelo (no piloto o Gemma 2 tem o seu)."""
    respostas = PASTA / f"geradores_{rodada}_k30.jsonl"
    contextos = {"*": PASTA / f"contextos_{rodada}_k30.jsonl"}
    if rodada == "piloto":
        contextos["gemma2:9b"] = PASTA / "contextos_gemma_k30.jsonl"
    return respostas, contextos


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rodada", required=True, help="piloto ou golden_v0_ouro")
    ap.add_argument("--juiz", required=True, help="provedor:modelo, ex.: openai:gpt-6.3-astra")
    ap.add_argument("--esforco", choices=["none", "low", "medium", "high"], default=None)
    ap.add_argument("--preco", nargs=2, type=float, required=True, metavar=("ENTRADA", "SAIDA"))
    ap.add_argument("--teto-usd", type=float, default=5.0)
    ap.add_argument("--limite", type=int, default=None, help="julga no máximo N respostas")
    args = ap.parse_args()

    provedor, modelo = args.juiz.split(":", 1)
    slug = re.sub(r"[^a-z0-9.]+", "-", modelo.lower())
    saida = PASTA / f"juiz_{slug}_{args.rodada}_k30.jsonl"
    respostas_path, contextos_path = arquivos(args.rodada)
    respostas = [r for r in ler_jsonl(respostas_path) if not r.get("erro")]
    contextos = {
        nome: {c["id"]: c for c in ler_jsonl(caminho)} for nome, caminho in contextos_path.items()
    }
    anteriores = ler_jsonl(saida)
    feitos = {(r["id"], r["modelo"]) for r in anteriores if r.get("nota") is not None}
    gasto = sum(float(r.get("custo_usd") or 0) for r in anteriores)
    entrada_usd, saida_usd = args.preco

    carregar_dotenv()
    juiz = criar(
        ModeloConfig(provedor=provedor, modelo=modelo, max_tokens=2048, esforco=args.esforco)
    )
    print(
        f"juiz={args.juiz} esforco={args.esforco} rodada={args.rodada} "
        f"respostas={len(respostas)} feitas={len(feitos)} gasto_usd={gasto:.4f}",
        flush=True,
    )
    feitas_agora = 0
    with saida.open("a", encoding="utf-8") as arquivo:
        for item in respostas:
            if (item["id"], item["modelo"]) in feitos:
                continue
            if gasto >= args.teto_usd:
                print(f"parei no teto gasto_usd={gasto:.4f}", flush=True)
                break
            if args.limite is not None and feitas_agora >= args.limite:
                print(f"parei no limite de {args.limite}", flush=True)
                break
            contexto = contextos.get(item["modelo"], contextos["*"])[item["id"]]
            mensagens = [
                {"role": "system", "content": SISTEMA},
                {"role": "user", "content": montar_usuario(item, contexto)},
            ]
            base = {
                "id": item["id"],
                "tipo": item["tipo"],
                "modelo": item["modelo"],
                "provedor": item["provedor"],
                "juiz": args.juiz,
                "esforco": args.esforco,
            }
            try:
                gerada = juiz.gerar(mensagens, formato_json=True)
                corpo = extrair_json(gerada.texto)
                nota = nota_valida(corpo.get("nota"))
                if nota is None:
                    raise ValueError(f"nota fora de 0 a 10: {corpo.get('nota')!r}")
                custo = (
                    gerada.tokens_entrada / 1e6 * entrada_usd
                    + gerada.tokens_saida / 1e6 * saida_usd
                )
                registro = {
                    **base,
                    "nota": nota,
                    "motivo": str(corpo.get("motivo", ""))[:400],
                    "tokens_entrada": gerada.tokens_entrada,
                    "tokens_saida": gerada.tokens_saida,
                    "latencia_s": round(gerada.latencia_s, 3),
                    "custo_usd": round(custo, 6),
                }
            except Exception as erro:
                registro = {**base, "nota": None, "custo_usd": 0.0, "erro": str(erro)[:300]}
            gasto += float(registro["custo_usd"])
            feitas_agora += 1
            arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")
            arquivo.flush()
            erro = f" erro {registro['erro']}" if "erro" in registro else ""
            print(
                f"{registro['id']} {registro['modelo']} nota={registro['nota']} "
                f"in={registro.get('tokens_entrada')} out={registro.get('tokens_saida')} "
                f"gasto_usd={gasto:.4f}{erro}",
                flush=True,
            )
    print(f"arquivo={saida} gasto_usd={gasto:.4f}", flush=True)


if __name__ == "__main__":
    main()
