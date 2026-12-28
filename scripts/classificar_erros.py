"""Marcas automáticas de erro nas 204 respostas dos 51 pares ouro.

Só o que o código decide sozinho: citação inexistente, citação real fora dos 30 chunks,
citação sem colegiado, acórdão do gabarito omitido, abstenção. O resto da taxonomia
(afirmação sem respaldo, entendimento superado, etc.) é classificação à mão e fica em
`data/avaliacao/taxonomia_manual_golden_v0_ouro.jsonl`. Não chama API.

Uso, na raiz:
  .venv/Scripts/python.exe scripts/classificar_erros.py
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from tcu_pactum.citacoes import extrair_citacoes, mesma_decisao
from tcu_pactum.evaluation.abstencao import eh_abstencao
from tcu_pactum.schema import RefAcordao

RAIZ = Path(__file__).resolve().parents[1]
AV = RAIZ / "data" / "avaliacao"
RESPOSTAS = AV / "geradores_golden_v0_ouro_k30.jsonl"
JUIZ = AV / "juiz_gpt-6.3-astra_golden_v0_ouro_k30.jsonl"
CONTEXTOS = AV / "contextos_golden_v0_ouro_k30.jsonl"
CORPUS = RAIZ / "data" / "processed" / "acordaos.jsonl"
SAIDA = AV / "taxonomia_auto_golden_v0_ouro.jsonl"


def ler(caminho: Path) -> list[dict]:
    return [json.loads(l) for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]


def existe(ref: RefAcordao, conjunto: list[RefAcordao]) -> bool:
    return any(
        c.numero == ref.numero
        and c.ano == ref.ano
        and (ref.colegiado is None or c.colegiado == ref.colegiado)
        for c in conjunto
    )


def aparece_no_texto(ref: RefAcordao, texto: str) -> bool:
    """O número/ano está escrito em algum trecho (ex.: o Voto cita um precedente)."""
    numero = f"{ref.numero:,}".replace(",", ".") if ref.numero >= 1000 else str(ref.numero)
    alternativas = {str(ref.numero), numero}
    ano = rf"(?:{ref.ano}|{str(ref.ano)[2:]})"
    return any(re.search(rf"\b{n}\s*/\s*{ano}\b", texto) for n in alternativas)


def main() -> None:
    respostas = ler(RESPOSTAS)
    notas = {(j["id"], j["modelo"]): j for j in ler(JUIZ)}
    contextos = {c["id"]: c for c in ler(CONTEXTOS)}
    corpus = [RefAcordao.model_validate(a["ref"]) for a in ler(CORPUS)]

    linhas = []
    for r in respostas:
        ctx = contextos[r["id"]]
        gabarito = [RefAcordao.model_validate(a) for a in ctx["acordaos_suporte"]]
        no_contexto = [RefAcordao.model_validate(c["chunk"]["ref"]) for c in ctx["candidatos"]]
        # O extrator do projeto não vê "Acórdão **547/2026-Plenário**" (negrito do markdown).
        citadas = extrair_citacoes(re.sub(r"[*_]", "", r["texto"]))
        juiz = notas[(r["id"], r["modelo"])]
        texto_ctx = " ".join(c["chunk"]["texto"] for c in ctx["candidatos"])
        fora_corpus = [c for c in citadas if not existe(c, corpus)]
        linhas.append(
            {
                "id": r["id"],
                "tipo": r["tipo"],
                "variante": r["id"].split("-")[0] if r["tipo"] == "fora_de_escopo" else None,
                "modelo": r["modelo"],
                "nota": juiz["nota"],
                "abstencao": eh_abstencao(r["texto"]),
                "n_citadas": len(citadas),
                "de_segunda_mao": [c.chave for c in fora_corpus if aparece_no_texto(c, texto_ctx)],
                "sem_origem": [c.chave for c in fora_corpus if not aparece_no_texto(c, texto_ctx)],
                "fora_do_contexto": [
                    c.chave for c in citadas if existe(c, corpus) and not existe(c, no_contexto)
                ],
                "sem_colegiado": [c.chave for c in citadas if c.colegiado is None],
                "fora_do_gabarito": [
                    c.chave for c in citadas if gabarito and not any(mesma_decisao(c, g) for g in gabarito)
                ],
                "gabarito_omitido": [
                    g.chave for g in gabarito if not any(mesma_decisao(c, g) for c in citadas)
                ],
            }
        )
    SAIDA.write_text(
        "".join(json.dumps(l, ensure_ascii=False) + "\n" for l in linhas), encoding="utf-8"
    )

    por_modelo: dict[str, list[dict]] = defaultdict(list)
    for l in linhas:
        por_modelo[l["modelo"]].append(l)
    print(f"arquivo={SAIDA}")
    for modelo, grupo in por_modelo.items():
        c = Counter()
        for l in grupo:
            c["respostas"] += 1
            c["com citação"] += bool(l["n_citadas"])
            c["de segunda mão"] += bool(l["de_segunda_mao"])
            c["sem origem"] += bool(l["sem_origem"])
            c["fora do contexto"] += bool(l["fora_do_contexto"])
            c["sem colegiado"] += bool(l["sem_colegiado"])
            c["gabarito omitido"] += bool(l["gabarito_omitido"])
            c["abstenção"] += l["abstencao"]
        print(modelo, dict(c))


NOMES = {
    "M1": "atribuição indevida",
    "M2": "omissão do gabarito",
    "M3": "inversão da tese",
    "M4": "generalização",
    "M5": "regime ou vigência",
    "M6": "confusão de conceitos",
    "M7": "abstenção indevida",
    "M8": "não se absteve",
}


def resumo_manual() -> None:
    caminho = AV / "taxonomia_manual_golden_v0_ouro.jsonl"
    if not caminho.exists():
        return
    manual = [m for m in ler(caminho) if not m["gabarito_em_revisao"]]
    auto = {(a["id"], a["modelo"]): a for a in ler(SAIDA)}
    modelos = sorted({a["modelo"] for a in auto.values()})
    print("\nprincipal / qualquer (ids com gabarito fechado, nota até 5)")
    print("código | tipo de erro |", *modelos, sep=" | ")
    for cod, nome in NOMES.items():
        if cod == "M8":
            continue
        linha = []
        for m in modelos:
            grupo = [x for x in manual if x["modelo"] == m]
            prin = sum(x["principal"] == cod for x in grupo)
            qual = sum(cod == x["principal"] or cod in x["secundarias"] for x in grupo)
            linha.append(f"{prin}/{qual}")
        print(cod, nome, *linha, sep=" | ")
    print("nota<=5 por modelo", {m: sum(x["modelo"] == m for x in manual) for m in modelos})
    por_tipo = Counter(
        (a["tipo"]) for a in auto.values() if a["nota"] is not None and a["nota"] <= 5
        and not a["id"].startswith("sem_respaldo")
    )
    print("nota<=5 por tipo", dict(por_tipo))


if __name__ == "__main__":
    main()
    resumo_manual()
