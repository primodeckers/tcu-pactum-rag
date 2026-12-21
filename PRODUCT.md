# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Servidores que consultam a jurisprudência do TCU sobre licitações e contratos no trabalho: pregoeiros, agentes de contratação, gestores e auditores. Chegam com uma dúvida concreta de um certame ou contrato ("posso exigir isso no edital?", "o TCU mudou de entendimento com a Lei 14.133?") e precisam de uma resposta curta que aponte o acórdão para conferir.

A banca da disciplina (Prof. Marcelo Pita) vê a tela funcionando na apresentação de 19/12/2026, no papel de quem consulta. A tela é desenhada para o servidor, não para a banca.

## Product Purpose

Assistente de consulta do projeto TCU-Pactum-RAG: pergunta em linguagem natural, resposta com os acórdãos citados, gerada só a partir dos trechos recuperados do corpus. O mesmo pipeline serve ao benchmark que compara arquiteturas de RAG; o assistente é a parte demonstrável dele. Sucesso é o servidor chegar ao acórdão certo e conseguir conferir a resposta no trecho de onde ela saiu.

## Positioning

Corpus aberto do próprio TCU (acórdãos de 2021 a 2026, licitações e contratos, **4.903** decisões de mérito indexadas em BGE-M3), geração multi-modelo (Ollama local na RTX 4090 e APIs Maritaca/OpenAI/Anthropic), e cada citação da resposta conferida contra os trechos recuperados. A resposta se abstém quando a base não sustenta a pergunta.

## Operating Context

- Desktop, durante a análise de um edital, de uma impugnação ou de um contrato.
- A resposta leva de segundos a mais de um minuto: o modelo roda na RTX 4090 local; com streaming, o texto e o rodapé começam a aparecer assim que o primeiro token chega (trechos no mesmo instante).
- O servidor lê a resposta e depois o trecho do Voto ou do Acórdão para conferir.

## Capabilities and Constraints

- API: `POST /api/perguntar` com pergunta, filtros opcionais e `provedor`/`modelo`; responde em **Server-Sent Events** (`inicio` → `trechos`+`delta`*`progresso`* → `final`|`erro`). O evento final traz resposta, abstenção, citações ("no contexto"), trechos, filtros, **provedor/modelo efetivos**, tokens e tempos. Trechos só aparecem **junto com o primeiro token**. `GET /api/saude` diz se o índice terminou de carregar.
- UI consome o stream (`ReadableStream`): texto e rodapé (tokens/tempos) atualizam ao vivo; timeout **180s** com abort e spinner que reseta em erro.
- Seletor (geradores): Qwen (`qwen3:14b`), Gemma 2 (`gemma2:9b`, `num_ctx=8192`), Sabiá 4 (`sabia-4`), GPT 5.2 (`gpt-5.2`). O Gemma 3 12B (`gemma3:12b`) roda nos experimentos, ainda fora do seletor. Opus **não** está no seletor — só juiz (API). `Gemma 3 27B` removido. Chaves no `.env` local.
- Filtros: período da sessão, colegiado (Plenário, Primeira Câmara, Segunda Câmara), regime legal (8.666, 14.133, ambos). Os filtros também saem do texto da pergunta.
- Só Voto e Acórdão estão indexados; o Relatório traz alegações das partes, não o entendimento do Tribunal.
- A resposta pode citar acórdão que a busca não trouxe; a tela precisa marcar isso.
- Terminologia: acórdão, colegiado, relator, sessão, Voto, Acórdão (seção), regime legal, Lei 8.666/1993, Lei 14.133/2021.

## Evidence on Hand

- Corpus real (**4.903** acórdãos) e índice BGE-M3 em `data/indices/` (fora do Git).
- Golden: **153** candidatos; piloto Opus (**20** pares em `data/golden/piloto_juiz_opus.jsonl`: 11/8/1). Revisão humana do piloto feita (10 ouro). Em 20/12 o Opus triou os demais e a fila de 40 e a amostra de 20 passaram por revisão humana: `golden_v0.jsonl` com 51 ouro e 75 prata (sem humano). Recall@30 = 0,82 nos ouro e 0,88 na prata (20/12). Geradores nos 51 ouro com juiz corrigido (gpt-6.3-astra): GPT 8,3 e Sabiá 7,6 empatam, Qwen 6,3, Gemma 3 5,5 (21/12). **Agora:** amostra cega do juiz e revisão dos `sem_respaldo` → relatório até **08/01/2027**. Demo **19/12:** RAG ao vivo.
- Geração testada: Qwen 3 14B, Gemma 2 9B (~58 tok/s), Sabiá 4 (Maritaca sem stream nativo; às vezes lenta), GPT 5.2. Juiz Opus com `ANTHROPIC_API_KEY` local (Claude Max ≠ API).
- Pipeline em três momentos: ingestão offline, indexação offline (BGE-M3/Qdrant), consulta online (híbrida + SSE + UI).
- Ollama local: `keep_alive=30m` entre consultas.
- Exemplo já gerado (Qwen): atestado de capacidade técnica acima de 50% (Acórdãos 1621/2021, 1378/2023 e 534/2026-Plenário).
- A tela de **consulta** (`/`) não exibe números de acerto. O **`/dashboard`** separa a origem: fidelidade e correção factual são RAGAS, já medidas nos 153 candidatos do Qwen (0,814 e 0,738 nas 138 respostas com frase; 15 abstenções sem nota). Recall, citação, abstenção, latência e custo são código do projeto. A tabela RAGAS tem cabeçalho nas duas colunas. A régua do RAGAS: o Opus quebra a resposta em frases curtas e marca 0 ou 1, conforme dê para tirar a frase direto do enunciado. A nota é a fração de 1. Nos 10 pares do Golden (não são 30 pares), o mesmo dashboard mostra a nota do juiz de 0 a 10 nas respostas de cinco geradores (Sabiá 6,1, GPT 5,9, Gemma 3 5,9, Qwen 5,7, Gemma 2 4,2; juiz US$ 0,86). O Gemma 2 leva o rótulo contexto truncado: a janela de 8.192 tokens não comporta os 30 chunks, a entrada ficou em cerca de 4 mil tokens, e a fidelidade 0,647 com correção 0,311 não se compara direto com os outros. Os outros quatro viram os 30 chunks: Sabiá 0,968 e 0,404, GPT 0,989 e 0,516, Gemma 3 12B 0,939 e 0,309, Qwen 0,932 e 0,266. O Qwen foi refeito em 20/12 com `num_ctx` 32768, porque com 16384 o Ollama também o truncava. RAGAS: US$ 9,44 na primeira rodada e US$ 4,07 na refeita.

## Product Principles

- A resposta sempre leva ao acórdão: toda afirmação aponta para um trecho que o servidor pode ler.
- Mostrar a incerteza em vez de escondê-la: citação fora do contexto e abstenção ficam visíveis.
- Não se passar pelo TCU: o projeto é acadêmico, e a tela diz que não substitui a leitura do acórdão.
- O tempo de espera é real e precisa ser honesto, não disfarçado.

## Accessibility & Inclusion

Texto jurídico longo em português: leitura confortável, contraste alto e navegação por teclado.
