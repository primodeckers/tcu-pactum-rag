# Limitações de cronograma e de escala

Registro de 15/12/2026. A demo do RAG é sábado, 19/12/2026. O relatório fecha em 08/01/2027. De hoje (terça, 15/12) até sábado são três dias.

## O Golden de 100 pares não cabe antes da demo

A estimativa para sair dos 10 pares assinados e chegar a 100, com verificação, é de cerca de **11 horas de relógio**. Não cabe numa noite, e a assinatura humana é o que trava.

| Etapa | Tempo |
|---|---|
| Juiz Opus nos 90 pares novos | 1 a 2 h de máquina |
| Revisão humana (Renê, Alexandre e Elisângela) | 1,5 h por pessoa se a fila for só dúvida; cerca de 3 h por pessoa se incluir os rejeitados |
| Quatro geradores (Gemma, Qwen, Sabiá, GPT) nos 100, com a avaliação | 4 a 6 h |
| Recall@K nos 100 | cerca de 1 h |

Os 153 candidatos já existem. O Opus, no piloto de 20, levou 2,1 segundos por par. A hora a duas horas cobrem o lote novo e a busca de produção anexada ao julgamento. No piloto, 10 de 20 julgados foram publicados. Nesse ritmo, os 133 que ainda não passaram pelo juiz rendem perto de 70 pares assinados, não 90.

### Atualização de 20/12

O gargalo de máquina foi vencido antes do esperado: o Opus julgou os 139 candidatos restantes em cerca de 10 minutos, por US$ 0,63, e saíram **99 aceitos**, não ~70 (taxa de 71%, contra 55% no piloto). O `golden_v0.jsonl` tem 109 pares, mas só **10 têm revisão humana**; os 99 da prata têm só a triagem do Opus e o piloto só deu 5 pares aceitos pelo Opus com revisão humana (4 mantidos, 1 editado, nenhum rejeitado), o que não basta para estimar o erro. A revisão humana da fila (40) e da amostra (20) é o que falta. Ressalvas: 15 dos 99 são `sem_respaldo` idênticos, e evolução tem só 5 pares aceitos. Na mesma data a fila de 40 e esses 5 pares de evolução passaram por revisão humana: o `golden_v0.jsonl` ficou com 32 ouro e 94 prata. Depois veio a amostra de 20 da prata (0 rejeitados, 5 editados), e o Golden ficou com 51 ouro e 75 prata. Ver `data/golden/CURADORIA.md`. O Recall@K nos dois níveis levou minutos, não a hora prevista: Recall@30 = 0,82 nos ouro e 0,88 na prata, com evolução em 0,50 (`docs/PROJETO.md`, estágio 1).

### Atualização de 21/12 · troca do juiz

O crédito da API da Anthropic acabou em 20/12 com o juiz Opus em 175 de 204 respostas dos 51 ouro. O juiz das respostas passou a ser o `gpt-6.3-astra`, pela OpenAI, e foi corrigido no mesmo passo: lê os chunks inteiros e não sabe qual modelo respondeu. As 204 respostas custaram US$ 9,15, o piloto US$ 2,09. Com isso o projeto deixa de depender do Opus 4.5, que sai do ar em 22/01/2027. O RAGAS ainda usa o Opus; para rodar nos 51 ouro, ou volta o crédito da Anthropic ou ele passa a usar um modelo da OpenAI.

## O que a demo de sábado mostra

A demo usa os **10 pares já validados** (`golden_piloto_v0`), o Recall da busca de produção e as respostas do Qwen, do Sabiá e do GPT nesses 10. A escala para 100 não entra na demo.

## O que fica para depois de sábado

Entre sábado 19/12 e 08/01: o juiz Opus no restante dos candidatos, a revisão humana, a publicação dos pares assinados, o Recall@K nesses pares e os quatro geradores neles. Esse bloco cabe antes da entrega do relatório.

## A janela de contexto: Gemma 2 e Qwen

O prompt com os 30 chunks tem cerca de 23 mil tokens (23.203 no primeiro par, 17 a 24 mil nos 10), e o Ollama avalia só metade de `num_ctx`. Medido em 20/12: o Gemma 2 9B (`num_ctx` 8.192) avaliou 4.099 tokens, e o Qwen com `num_ctx` 16.384 avaliou 8.194. Os dois foram truncados na primeira rodada; este registro, até 19/12, só apontava o Gemma. Sabiá e GPT receberam os 30 chunks. Em 20/12 o Qwen foi refeito com `num_ctx` 32.768 e o `gemma3:12b` (128k de janela, também a 32.768) entrou no lugar do Gemma 2. A série antiga do Qwen foi descartada. O Gemma 2 continua na série como contexto truncado e não se compara com os outros. Nos 10 pares, fidelidade e correção factual: Sabiá 0,968 e 0,404, GPT 0,989 e 0,516, Gemma 3 0,939 e 0,309, Qwen 0,932 e 0,266, Gemma 2 truncado 0,647 e 0,311. Nota do juiz: 6,1, 5,9, 5,9, 5,7 e 4,2. Custo: RAGAS US$ 9,44 na primeira rodada e US$ 4,07 na refeita; juiz US$ 0,86.

## Caso de borda: Acórdão 469/2026-Plenário

A pergunta do `multi_hop-004` pede certidão de acervo técnico (CAT) emitida pelo Crea para uma empresa. O acórdão está no índice. O texto fala do art. 67 da Lei 14.133 e de inscrição no conselho. As palavras da pergunta não estão nesse texto. A limitação é do corpus: a busca devolve o que o texto indexado contém. O pipeline ranqueou os trechos que existem. Detalhe da medição em `docs/PROJETO.md`, na seção de limitações conhecidas do estágio 1.

## O que o dashboard já mostra

Fidelidade e correção factual vêm do RAGAS e a série dos 153 candidatos do Qwen já rodou (0,814 e 0,738 nas 138 respostas com frase). A tabela em `/dashboard` nomeia as duas colunas: Fidelidade (fração das frases da resposta que o juiz achou no enunciado) e Correção factual (também cobra o pedaço do enunciado que a resposta omitiu). A régua é 0 ou 1 por frase: o Opus quebra a resposta em frases curtas e pergunta se dá para tirar a frase direto do enunciado. Recall, citação, abstenção e latência são código do projeto e já têm série nos 10 pares: Sabiá, GPT, Qwen (refeito a 32k), Gemma 3 12B e Gemma 2 (truncado). A nota do juiz nessas 50 respostas é outra régua, de 0 a 10, e custou US$ 0,86. Médias: Sabiá 6,1, GPT 5,9, Gemma 3 5,9, Qwen 5,7, Gemma 2 4,2. O que falta antes de 08/01 é o Golden de 100 e os geradores nele, com `num_ctx` 32768 nos locais.
