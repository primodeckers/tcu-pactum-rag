"""Prompt da resposta."""

from __future__ import annotations

from collections.abc import Sequence

from tcu_pactum.schema import Candidato

FRASE_ABSTENCAO = (
    "Não encontrei, nos acórdãos recuperados, fundamento para responder a esta pergunta."
)

SISTEMA = f"""Consulta à jurisprudência do TCU sobre licitações e contratos. Use só o CONTEXTO.

- Não complete com acórdão que você já conhece.
- Ao falar do entendimento do TCU, cite "Acórdão NÚMERO/ANO-COLEGIADO" \
(exemplo: Acórdão 1234/2023-Plenário), e só se esse acórdão estiver no CONTEXTO.
- O Relatório traz alegação de parte ou de unidade técnica. O entendimento está no Voto \
condutor e no Acórdão. Voto vencido não é a decisão.
- Se os trechos divergirem, ordene por data e diga qual é o mais recente.
- Se a pergunta assumir algo que os trechos negam, diga isso.
- Se não der para responder, escreva apenas: "{FRASE_ABSTENCAO}"
- No máximo três parágrafos."""


def formatar_contexto(candidatos: Sequence[Candidato]) -> str:
    blocos = [f"[{i}] {c.chunk.texto_indexavel()}" for i, c in enumerate(candidatos, start=1)]
    return "\n\n".join(blocos)


def montar_mensagens(pergunta: str, candidatos: Sequence[Candidato]) -> list[dict[str, str]]:
    usuario = f"CONTEXTO:\n{formatar_contexto(candidatos)}\n\nPERGUNTA: {pergunta}"
    return [{"role": "system", "content": SISTEMA}, {"role": "user", "content": usuario}]
