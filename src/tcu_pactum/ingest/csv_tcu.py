"""Lê os CSVs de jurisprudência do TCU. Colunas do dicionário de dados do portal."""

from __future__ import annotations

import csv
import sys
from collections.abc import Iterator
from datetime import date, datetime
from pathlib import Path

from tcu_pactum.citacoes import normalizar_colegiado
from tcu_pactum.ingest.html import html_para_paragrafos
from tcu_pactum.ingest.regime import detectar_regime
from tcu_pactum.schema import Acordao, Enunciado, RefAcordao, Secao

csv.field_size_limit(sys.maxsize)

_COLUNAS_SECAO = {
    "SUMARIO": Secao.SUMARIO,
    "RELATORIO": Secao.RELATORIO,
    "VOTO": Secao.VOTO,
    "ACORDAO": Secao.ACORDAO,
    "DECLARACAOVOTO": Secao.DECLARACAO_VOTO,
}

Linha = dict[str, str | None]


def _campo(linha: Linha, nome: str) -> str:
    return (linha.get(nome) or "").strip()


def _data(texto: str) -> date | None:
    if not texto:
        return None
    return datetime.strptime(texto[:10], "%d/%m/%Y").date()


def _linhas(caminho: Path, delimitador: str | None) -> Iterator[Linha]:
    with caminho.open(encoding="utf-8-sig", newline="") as f:
        if delimitador is None:
            cabecalho = f.readline()
            f.seek(0)
            delimitador = max("|;,\t", key=cabecalho.count)
        yield from csv.DictReader(f, delimiter=delimitador)


def _ref(linha: Linha) -> RefAcordao:
    return RefAcordao(
        numero=int(_campo(linha, "NUMACORDAO")),
        ano=int(_campo(linha, "ANOACORDAO")),
        colegiado=normalizar_colegiado(_campo(linha, "COLEGIADO")),
    )


def ler_acordaos(
    caminho: Path | str,
    delimitador: str | None = None,
    apenas_oficializados: bool = True,
    excluir_relacao: bool = True,
) -> Iterator[Acordao]:
    """Pula o que não está oficializado e acórdão de relação, que não tem voto."""
    for linha in _linhas(Path(caminho), delimitador):
        situacao = _campo(linha, "SITUACAO")
        if apenas_oficializados and situacao.upper() != "OFICIALIZADO":
            continue
        if excluir_relacao and "RELA" in _campo(linha, "TIPO").upper():
            continue
        data_sessao = _data(_campo(linha, "DATASESSAO"))
        if data_sessao is None:
            continue
        secoes = {
            secao: paragrafos
            for coluna, secao in _COLUNAS_SECAO.items()
            if (paragrafos := html_para_paragrafos(linha.get(coluna)))
        }
        texto_decisorio = "\n".join(secoes.get(Secao.VOTO, []) + secoes.get(Secao.ACORDAO, []))
        yield Acordao(
            ref=_ref(linha),
            key=_campo(linha, "KEY"),
            data_sessao=data_sessao,
            relator=_campo(linha, "RELATOR"),
            tipo_processo=_campo(linha, "TIPOPROCESSO"),
            assunto=_campo(linha, "ASSUNTO"),
            situacao=situacao,
            autor_voto_vencedor=_campo(linha, "MINISTROAUTORVOTOVENCEDOR"),
            regime=detectar_regime(texto_decisorio),
            secoes=secoes,
        )


def ler_jurisprudencia_selecionada(
    caminho: Path | str, delimitador: str | None = None
) -> Iterator[Enunciado]:
    for linha in _linhas(Path(caminho), delimitador):
        if not _campo(linha, "NUMACORDAO").isdigit():
            continue
        yield Enunciado(
            key=_campo(linha, "KEY"),
            ref=_ref(linha),
            enunciado=_campo(linha, "ENUNCIADO"),
            excerto=" ".join(html_para_paragrafos(linha.get("EXCERTO"))),
            area=_campo(linha, "AREA"),
            tema=_campo(linha, "TEMA"),
            subtema=_campo(linha, "SUBTEMA"),
            data_sessao=_data(_campo(linha, "DATASESSAOFORMATADA")),
        )
