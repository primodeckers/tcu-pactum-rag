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

## O que a demo de sábado mostra

A demo usa os **10 pares já validados** (`golden_piloto_v0`), o Recall da busca de produção e as respostas do Qwen, do Sabiá e do GPT nesses 10. A escala para 100 não entra na demo.

## O que fica para depois de sábado

Entre sábado 19/12 e 08/01: o juiz Opus no restante dos candidatos, a revisão humana, a publicação dos pares assinados, o Recall@K nesses pares e os quatro geradores neles. Esse bloco cabe antes da entrega do relatório.

## Gemma e os 30 chunks

O Gemma 2 9B está com janela de 8.192 tokens (`num_ctx` em `configs/exemplo_estagio2.yaml`). A produção devolve 30 chunks. Essa lista não cabe na janela. Nas 10 respostas do piloto, a entrada que o Ollama avaliou ficou em cerca de 4 mil tokens, não nos 30 chunks. A série RAGAS do Gemma foi medida contra essa cauda truncada. Não é comparável direto com Sabiá e GPT, que receberam os 30 chunks. O Golden piloto tem 10 pares, não 30: cada modelo tem 10 respostas. Nos 10, a fidelidade e a correção factual ficaram em 0,968 e 0,404 no Sabiá, 0,989 e 0,516 no GPT, 0,742 e 0,266 no Qwen, e 0,647 e 0,311 no Gemma truncado. Custo US$ 9,44.

## Caso de borda: Acórdão 469/2026-Plenário

A pergunta do `multi_hop-004` pede certidão de acervo técnico (CAT) emitida pelo Crea para uma empresa. O acórdão está no índice. O texto fala do art. 67 da Lei 14.133 e de inscrição no conselho. As palavras da pergunta não estão nesse texto. A limitação é do corpus: a busca devolve o que o texto indexado contém. O pipeline ranqueou os trechos que existem. Detalhe da medição em `docs/PROJETO.md`, na seção de limitações conhecidas do estágio 1.

## O que o dashboard já mostra

Fidelidade e correção factual vêm do RAGAS e a série dos 153 candidatos do Qwen já rodou (0,814 e 0,738 nas 138 respostas com frase). A tabela em `/dashboard` nomeia as duas colunas: Fidelidade (fração das frases da resposta que o juiz achou no enunciado) e Correção factual (também cobra o pedaço do enunciado que a resposta omitiu). A régua é 0 ou 1 por frase: o Opus quebra a resposta em frases curtas e pergunta se dá para tirar a frase direto do enunciado. Recall, citação, abstenção e latência são código do projeto e já têm série nos 10: Sabiá, GPT e Qwen. A nota do juiz nessas 30 respostas é outra régua, de 0 a 10, e custou US$ 0,55. Médias: Sabiá 6,1, GPT 5,9, Qwen 4,0. O que falta antes de 08/01 é o Golden de 100 e os quatro geradores nele. O Gemma ainda não entra nos 30 chunks.
