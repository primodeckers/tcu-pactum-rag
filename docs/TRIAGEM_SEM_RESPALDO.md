# Triagem preliminar dos `sem_respaldo` (prata)

Feita em 28/12/2026 por Claude Code, para o revisor conferir. **Não é decisão:** quem assina é o revisor, lendo os trechos em `docs/CONFERENCIA_SEM_RESPALDO.md` (roteiro) e `data/golden/sem_respaldo_contextos.jsonl` (os 30 chunks inteiros).

**Como foi feita:** li por inteiro os 7 a 9 primeiros chunks de cada par e procurei palavras-chave da pergunta (ex.: "ex-combatente", "10.855", "assentamento", "tempo ficto") nos 30. Um trecho que responda sem usar essas palavras pode ter passado. Para nenhum par o Opus nem a busca indicam acórdão de suporte; a pergunta veio do enunciado de um acórdão que não está na base.

| Par | Sugestão | Por quê |
|---|---|---|
| sem_respaldo-001 | **ficar** | Pensão especial de ex-combatente não aparece nos 30. Há filha maior e invalidez, mas de pensão civil e militar (10407/2022, 788/2026, 383/2026). |
| sem_respaldo-002 | **ficar** | "Auxílio-funeral" só aparece como custo em proposta de licitação (7893/2021). Nada sobre os documentos do processo de pagamento. |
| sem_respaldo-003 | **ficar** | O 1777/2026 trata de magistrados e da EC 20/1998, mas de tempo de estágio, não da regra de transição do art. 8º, II. Perto do tema, sem responder. |
| sem_respaldo-004 | **ficar** (limite) | Os trechos trazem a base legal da transparência do Sistema S (art. 2º da Lei 12.527 no 2949/2021; art. 64-A no 398/2024) e a exigência de registrar os atos do processo seletivo (2885/2025, itens 9.1.2). Nenhum diz que os **resultados de todas as fases** devem ser publicados. Responde só a metade "fundamentos legais". |
| sem_respaldo-006 | **ficar** | Só há menção à certidão de tempo de contribuição como documento (2073/2021, 8233/2025). Nenhum trecho lista requisitos mínimos de conteúdo. |
| sem_respaldo-008 | **ficar** | A Lei 10.855/2004 não aparece em nenhum dos 30. |
| sem_respaldo-009 | **ficar** | O 1777/2026 e o 7957/2021 tratam de tempo de estágio e de tempo especial, não de usar tempo de aposentadoria para completar período antes da EC 20. |
| sem_respaldo-010 | **decidir: virar `busca_direta`, ou sair** | A pergunta tem resposta parcial nos trechos: nepotismo vedado (Súmula Vinculante 13 no 2882/2025 e no 9451/2021; Resolução CNJ 7/2015 no 245/2022, que veda parente de magistrado em cargo de direção e assessoramento). Mas os acórdãos usam isso em outros contextos (contratação de empresa, Sistema S), e o trecho "independentemente da vontade do Presidente do Tribunal" não tem apoio. Se virar `busca_direta`, a resposta deve ser só "não, é vedado" com SV 13 e Res. CNJ 7. Ler o 245/2022 inteiro antes. |
| sem_respaldo-011 | **ficar** | "Assentamento funcional" não aparece. Os 30 falam de prescrição em processos do TCU, não de registro em assentamento de servidor. |
| sem_respaldo-012 | **ficar** | "Recibado" aparece uma vez, como fato do caso (4157/2022), sem regra sobre progressão funcional. |
| sem_respaldo-013 | **ficar** | "Tempo ficto" só aparece de passagem no 3471/2024 (pensão civil, prescrição). Nada sobre Lei 3.313/1957, LC 51/1985 ou policial federal. |

**Resumo:** 10 ficam, 1 está em dúvida (010). Se a sugestão valer, 10 pares seguem como abstenção, o 010 sai ou vira busca direta, e **nenhum par novo de busca direta sai desta lista com certeza**. Isso conta contra a meta de 49 pares ouro: os `sem_respaldo` que ficam entram no ouro (são pares de abstenção), mas não aumentam os de resposta.

**Atenção:** uma abstenção certa depende de a busca não trazer o acórdão. Isso testa a busca de hoje, e uma busca melhor pode trazer. Vale registrar no Golden que a abstenção vale para o corpus de 4.903 acórdãos e esta busca.
