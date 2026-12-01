"""RAGAS com prompt em português gravado em disco.

`adaptar` traduz uma vez. A gente revisa o JSON e commita. As rodadas só `carregam`.
Na 0.4.4 o cliente da Anthropic não recebe temperature se a gente não passar.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from tcu_pactum.evaluation.abstencao import eh_abstencao

PROMPTS_POR_METRICA: dict[str, tuple[str, ...]] = {
    "faithfulness": ("statement_generator_prompt", "nli_statement_prompt"),
    "factual_correctness": ("prompt", "nli_prompt"),
}


def prompt_para_dict(prompt: Any) -> dict[str, Any]:
    return {
        "classe": type(prompt).__name__,
        "language": prompt.language,
        "instruction": prompt.instruction,
        "examples": [
            [entrada.model_dump(mode="json"), saida.model_dump(mode="json")]
            for entrada, saida in prompt.examples
        ],
    }


def aplicar_dict(prompt: Any, dados: dict[str, Any]) -> None:
    if dados["classe"] != type(prompt).__name__:
        raise ValueError(f"prompt salvo é {dados['classe']}, esperado {type(prompt).__name__}")
    prompt.language = dados["language"]
    prompt.instruction = dados["instruction"]
    prompt.examples = [
        (prompt.input_model.model_validate(e), prompt.output_model.model_validate(s))
        for e, s in dados["examples"]
    ]


def _arquivo(diretorio: Path, metrica: str, atributo: str) -> Path:
    return diretorio / f"{metrica}.{atributo}.json"


def salvar(metrica: Any, nome: str, diretorio: Path | str) -> None:
    diretorio = Path(diretorio)
    diretorio.mkdir(parents=True, exist_ok=True)
    for atributo in PROMPTS_POR_METRICA[nome]:
        dados = prompt_para_dict(getattr(metrica, atributo))
        _arquivo(diretorio, nome, atributo).write_text(
            json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8"
        )


def carregar(metrica: Any, nome: str, diretorio: Path | str) -> None:
    for atributo in PROMPTS_POR_METRICA[nome]:
        caminho = _arquivo(Path(diretorio), nome, atributo)
        if not caminho.exists():
            raise FileNotFoundError(f"{caminho} não existe; rode `adaptar` e revise o resultado")
        aplicar_dict(getattr(metrica, atributo), json.loads(caminho.read_text(encoding="utf-8")))


async def adaptar(metrica: Any, nome: str, tradutor: Any, diretorio: Path | str) -> None:
    """Traduz com `tradutor` e grava. Não usar o arquivo sem ler antes."""
    for atributo in PROMPTS_POR_METRICA[nome]:
        original = getattr(metrica, atributo)
        adaptado = await original.adapt("portuguese", llm=tradutor, adapt_instruction=True)
        setattr(metrica, atributo, adaptado)
    salvar(metrica, nome, diretorio)


def criar_metricas(juiz: Any, diretorio: Path | str) -> dict[str, Any]:
    from ragas.metrics.collections import FactualCorrectness, Faithfulness

    metricas = {
        "faithfulness": Faithfulness(llm=juiz),
        "factual_correctness": FactualCorrectness(llm=juiz, mode="f1"),
    }
    for nome, metrica in metricas.items():
        carregar(metrica, nome, diretorio)
    return metricas


async def avaliar(
    metricas: dict[str, Any],
    pergunta: str,
    resposta: str,
    contextos: list[str],
    referencia: str | None,
) -> dict[str, float | None]:
    """Abstenção não tem afirmação para julgar, então faithfulness fica de fora."""
    if eh_abstencao(resposta):
        return {"faithfulness": None, "factual_correctness": None}
    fidelidade = await metricas["faithfulness"].ascore(
        user_input=pergunta, response=resposta, retrieved_contexts=contextos
    )
    correcao = None
    if referencia:
        resultado = await metricas["factual_correctness"].ascore(
            response=resposta, reference=referencia
        )
        correcao = resultado.value
    return {"faithfulness": fidelidade.value, "factual_correctness": correcao}
