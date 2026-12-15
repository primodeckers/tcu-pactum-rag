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
- Seletor: Qwen (`qwen3:14b`), Gemma 2 (`gemma2:9b`, `num_ctx=8192`), Sabiá 4 (`sabia-4`), GPT 5.2 (`gpt-5.2`), Opus (`claude-opus-4-5`). `Gemma 3 27B` removido. Chaves só no `.env` local (bloqueado no `.gitignore`).
- Filtros: período da sessão, colegiado (Plenário, Primeira Câmara, Segunda Câmara), regime legal (8.666, 14.133, ambos). Os filtros também saem do texto da pergunta.
- Só Voto e Acórdão estão indexados; o Relatório traz alegações das partes, não o entendimento do Tribunal.
- A resposta pode citar acórdão que a busca não trouxe; a tela precisa marcar isso.
- Terminologia: acórdão, colegiado, relator, sessão, Voto, Acórdão (seção), regime legal, Lei 8.666/1993, Lei 14.133/2021.

## Evidence on Hand

- Corpus real (**4.903** acórdãos) e índice BGE-M3 em `data/indices/` (fora do Git).
- Golden: **153** candidatos; fechar ~**100** com fluxo híbrido (juiz automático + revisão dos duvidosos e amostra; ~10–18 h). Meta Golden + relatório: **08/01/2027**. Apresentação (**19/12/2026**): RAG funcionando — Golden completo não bloqueia a demo.
- Geração testada: Qwen 3 14B (Ollama + streaming), Gemma 2 9B (Ollama, smoke 15/12 ~58 tok/s), Sabiá 4 (Maritaca; às vezes lenta/fila), GPT 5.2 (OpenAI). Opus juiz sem chave Anthropic.
- Pipeline em três momentos: ingestão offline, indexação offline (BGE-M3/Qdrant), consulta online (híbrida + SSE + UI).
- Ollama local: `keep_alive=30m` entre consultas.
- Exemplo já gerado (Qwen): atestado de capacidade técnica acima de 50% (Acórdãos 1621/2021, 1378/2023 e 534/2026-Plenário).
- Não há métricas de qualidade publicáveis ainda; a tela não deve exibir números de acerto.

## Product Principles

- A resposta sempre leva ao acórdão: toda afirmação aponta para um trecho que o servidor pode ler.
- Mostrar a incerteza em vez de escondê-la: citação fora do contexto e abstenção ficam visíveis.
- Não se passar pelo TCU: o projeto é acadêmico, e a tela diz que não substitui a leitura do acórdão.
- O tempo de espera é real e precisa ser honesto, não disfarçado.

## Accessibility & Inclusion

Texto jurídico longo em português: leitura confortável, contraste alto e navegação por teclado.
