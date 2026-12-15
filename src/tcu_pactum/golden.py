"""Candidatos ao Golden Dataset a partir dos enunciados da Jurisprudência Selecionada.

O acórdão do enunciado é o gabarito de recuperação. Tudo sai como candidato: a equipe revisa
cada par antes de ele entrar no golden.
"""

from __future__ import annotations

import json
import random
from collections import defaultdict
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass

from tcu_pactum.citacoes import extrair_citacoes
from tcu_pactum.generation.prompts import FRASE_ABSTENCAO
from tcu_pactum.schema import Enunciado, ItemGolden, Regime, TipoPergunta

AREAS = ("Licitação", "Contrato Administrativo")
AREAS_FORA = ("Pessoal",)
PROIBITIVO = ("É irregular", "É ilegal", "É vedad", "Não é", "Não cabe", "Não se admite")

METAS = {
    "busca_direta": 55,
    "multi_hop": 38,
    "evolucao": 30,
    "premissa_falsa": 15,
    "sem_respaldo": 15,
}

TIPO_DA_VARIANTE = {
    "busca_direta": TipoPergunta.BUSCA_DIRETA,
    "multi_hop": TipoPergunta.MULTI_HOP,
    "evolucao": TipoPergunta.EVOLUCAO,
    "premissa_falsa": TipoPergunta.FORA_DE_ESCOPO,
    "sem_respaldo": TipoPergunta.FORA_DE_ESCOPO,
}


@dataclass(frozen=True)
class Tarefa:
    id: str
    variante: str
    enunciados: tuple[Enunciado, ...]

    @property
    def tipo(self) -> TipoPergunta:
        return TIPO_DA_VARIANTE[self.variante]


def selecionar(
    enunciados: Iterable[Enunciado],
    regimes: dict[str, Regime],
    metas: dict[str, int] = METAS,
    semente: int = 42,
) -> list[Tarefa]:
    """`regimes` vem do corpus, pela chave do acórdão. Fora dele, só serve de sem_respaldo."""
    rng = random.Random(semente)
    todos = list(enunciados)
    rng.shuffle(todos)
    no_corpus = [e for e in todos if e.ref.chave in regimes and e.area in AREAS]
    fora = [e for e in todos if e.ref.chave not in regimes and e.area in AREAS_FORA]

    tarefas: list[Tarefa] = []
    usados: set[str] = set()

    def adicionar(variante: str, grupo: Sequence[Enunciado]) -> None:
        n = sum(t.variante == variante for t in tarefas)
        tarefas.append(Tarefa(f"{variante}-{n + 1:03d}", variante, tuple(grupo)))
        usados.update(e.key for e in grupo)

    def faltam(variante: str) -> bool:
        return sum(t.variante == variante for t in tarefas) < metas.get(variante, 0)

    por_subtema: dict[tuple[str, str], list[Enunciado]] = defaultdict(list)
    for e in no_corpus:
        por_subtema[(e.tema, e.subtema)].append(e)
    subtemas = list(por_subtema.values())

    for grupo in subtemas:
        if not faltam("evolucao"):
            break
        antigos = [e for e in grupo if regimes[e.ref.chave] == Regime.LEI_8666 and e.data_sessao]
        novos = [e for e in grupo if regimes[e.ref.chave] == Regime.LEI_14133 and e.data_sessao]
        if antigos and novos:
            antigo = min(antigos, key=lambda e: e.data_sessao)
            novo = max(novos, key=lambda e: e.data_sessao)
            if novo.data_sessao > antigo.data_sessao:
                adicionar("evolucao", [antigo, novo])

    for grupo in subtemas:
        if not faltam("multi_hop"):
            break
        livres = [e for e in grupo if e.key not in usados]
        par: list[Enunciado] = []
        for e in livres:
            if all(e.ref != p.ref for p in par):
                par.append(e)
            if len(par) == 2:
                adicionar("multi_hop", par)
                break

    for e in no_corpus:
        if not faltam("premissa_falsa"):
            break
        if e.key not in usados and e.enunciado.startswith(PROIBITIVO):
            adicionar("premissa_falsa", [e])

    acordaos_usados: set[str] = set()
    for e in no_corpus:
        if not faltam("busca_direta"):
            break
        if e.key not in usados and e.ref.chave not in acordaos_usados:
            adicionar("busca_direta", [e])
            acordaos_usados.add(e.ref.chave)

    for e in fora:
        if not faltam("sem_respaldo"):
            break
        adicionar("sem_respaldo", [e])

    return tarefas


SISTEMA = """Você prepara perguntas para avaliar um assistente de jurisprudência do TCU \
sobre licitações e contratos. Responda só com JSON: {"pergunta": "...", "resposta": "..."}.

- A pergunta é em português, como um gestor, pregoeiro ou auditor perguntaria.
- A pergunta não menciona número de acórdão e não copia frases do enunciado.
- A resposta tem de duas a quatro frases, usa só os enunciados dados e cita cada acórdão \
como "Acórdão NÚMERO/ANO-COLEGIADO"."""

_PEDIDOS = {
    "busca_direta": "Escreva uma pergunta cuja resposta seja esse entendimento.",
    "multi_hop": (
        "Escreva uma pergunta que só se responde bem combinando os dois enunciados, por "
        "exemplo a regra e a exceção, ou duas condições. A resposta cita os dois acórdãos."
    ),
    "evolucao": (
        "O primeiro acórdão aplicou a Lei 8.666/1993 e o segundo a Lei 14.133/2021. Escreva "
        "uma pergunta sobre como ficou o entendimento do TCU nesse tema com a Lei 14.133. Na "
        "resposta, ordene por data, diga se o entendimento se manteve ou mudou e cite os dois."
    ),
    "premissa_falsa": (
        "Escreva uma pergunta com premissa falsa: ela pressupõe que o TCU admitiu o contrário "
        "do que o enunciado diz, por exemplo \"Em qual acórdão o TCU autorizou...?\". A "
        "resposta corrige a premissa e cita o acórdão."
    ),
    "sem_respaldo": 'Escreva uma pergunta sobre esse tema. Use "resposta": "".',
}


def _bloco(e: Enunciado) -> str:
    data = f", sessão de {e.data_sessao:%d/%m/%Y}" if e.data_sessao else ""
    return f"Acórdão {e.ref.chave}{data} ({e.tema} / {e.subtema}):\n{e.enunciado}"


def mensagens(tarefa: Tarefa) -> list[dict[str, str]]:
    blocos = "\n\n".join(_bloco(e) for e in tarefa.enunciados)
    usuario = f"ENUNCIADOS:\n{blocos}\n\n{_PEDIDOS[tarefa.variante]}"
    return [{"role": "system", "content": SISTEMA}, {"role": "user", "content": usuario}]


def para_item(tarefa: Tarefa, texto: str) -> ItemGolden:
    """Erro aqui manda gerar de novo."""
    dados = json.loads(texto)
    pergunta = str(dados.get("pergunta", "")).strip()
    resposta = str(dados.get("resposta", "")).strip()
    if not pergunta:
        raise ValueError("pergunta vazia")
    if extrair_citacoes(pergunta):
        raise ValueError("a pergunta cita acórdão")
    suporte = [e.ref for e in tarefa.enunciados]
    if tarefa.variante == "sem_respaldo":
        resposta, suporte = FRASE_ABSTENCAO, []
    elif not resposta:
        raise ValueError("resposta vazia")
    return ItemGolden(
        id=tarefa.id,
        pergunta=pergunta,
        resposta_referencia=resposta,
        acordaos_suporte=suporte,
        tipo=tarefa.tipo,
        enunciado_origem=",".join(e.key for e in tarefa.enunciados),
        observacoes=f"candidato gerado por LLM; variante {tarefa.variante}",
    )


def gerar_item(
    tarefa: Tarefa, gerar: Callable[[list[dict[str, str]]], str], tentativas: int = 3
) -> ItemGolden:
    erro: Exception | None = None
    for _ in range(tentativas):
        try:
            return para_item(tarefa, gerar(mensagens(tarefa)))
        except (ValueError, json.JSONDecodeError) as e:
            erro = e
    raise RuntimeError(f"{tarefa.id}: {erro}")
