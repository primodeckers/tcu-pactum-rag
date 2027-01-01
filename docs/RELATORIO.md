# TCU-Pactum-RAG: um benchmark aberto de RAG para a jurisprudência do TCU, com modelos abertos em uma GPU contra APIs

**Rascunho 2, de 29/12/2026.** Formato: artigo. Autores: Renê Estevam Deckers, Alexandre Ferreira Ponte e Elisangela Osório. Disciplina IA Generativa / LLMs (Prof. Marcelo Pita).

> **Como ler este rascunho.** Os números vêm dos arquivos do repositório citados em cada seção. Trechos marcados **[RODAR]** indicam uma checagem ou medição que ainda pode ser feita. Nada marcado foi inventado: o que falta aparece como falta.

## Resumo

Consultar acórdãos do Tribunal de Contas da União é trabalhoso: as decisões são longas e o entendimento muda com o tempo, inclusive na passagem da Lei 8.666/1993 para a Lei 14.133/2021. Sistemas de geração aumentada por recuperação (RAG) ancoram a resposta em documentos, mas ainda alucinam em direito, e falta medição em português para o controle externo. Construímos um corpus de 4.903 acórdãos de licitações e contratos (2021 a 2026), uma busca híbrida com reranqueamento, um Golden Dataset de perguntas e respostas de referência em dois níveis (ouro, revisado por humano, e prata, só por juiz automático) e um pipeline que compara quatro geradores: dois modelos abertos numa única GPU de consumo (Qwen 3 14B e Gemma 3 12B) e duas APIs (Sabiá 4 e GPT 5.2). Nos 51 pares ouro com busca de produção, a busca traz ao menos um acórdão certo entre os 30 primeiros trechos em 94% dos casos e a nota do juiz separa dois grupos: GPT 5.2 (8,1) e Sabiá 4 (7,6) empatam no alto, e Qwen 3 (6,3) e Gemma 3 (5,4) ficam abaixo. O erro mais frequente em todos é atribuir a um acórdão uma tese que o trecho dele não sustenta, e a citação inventada de verdade é rara. Um segundo juiz de outra família (Claude Opus 4.5) dá notas mais altas, mas mantém a separação entre os dois grupos, e a fidelidade do RAGAS repete a ordem. Por mil consultas, as APIs custam de US$ 23 a 39 (R$ 125 a 212) e os modelos locais ficam abaixo de US$ 0,25 de energia, sem contar a compra da GPU.

## 1. Introdução

**O problema.** O inteiro teor de um acórdão do TCU tem Relatório, Voto e Acórdão, e a mesma questão aparece em decisões que mudam de posição ao longo dos anos. Quem consulta precisa achar a decisão certa, saber se ela ainda vale e citá-la sem erro. Um assistente que erra o número do acórdão, ou que atribui a ele o que ele não diz, é pior do que nenhum.

**Pergunta de pesquisa.** Quais escolhas de busca e de gerador dão a melhor precisão jurídica, a menor alucinação e o menor custo, e quanto um modelo aberto numa RTX 4090 fica atrás de uma API?

**Resultados.** Sobre 4.903 acórdãos do TCU (2021 a 2026), a busca de produção (híbrida, reranqueamento, 30 trechos) traz o acórdão certo entre os 30 primeiros em 94% das perguntas do Golden ouro (Recall@30 de 0,83). Quatro geradores receberam os mesmos 30 trechos e foram julgados às cegas por um juiz automático (uma amostra de 16 respostas com nota humana não concordou com ele, seção 8.2): GPT 5.2 (8,1) e Sabiá 4 (7,6) empatam no alto; Qwen 3 14B (6,3) e Gemma 3 12B (5,4), que rodam numa só RTX 4090, ficam cerca de 1,4 ponto abaixo. O Qwen chega perto das APIs em perguntas diretas (7,4 contra 7,6 e 7,8) e cai para 5,2, contra 8,2, quando a pergunta junta dois acórdãos. Cada mil consultas custam cerca de US$ 38 no GPT 5.2 e US$ 23 no Sabiá 4, contra US$ 0,12 a 0,20 de energia nos modelos locais. O erro dominante, nos quatro modelos, é atribuir ao acórdão uma tese que ele não traz; citação inventada de verdade é rara (3 respostas em 204).

**Contribuições.** (i) Um Golden Dataset aberto no repositório, com 64 pares revisados por humano (ouro) e 61 só com o juiz Opus (prata), sempre marcados; (ii) um pipeline reprodutível, com os comandos no README; (iii) uma comparação empírica de quatro geradores sobre a mesma busca; (iv) uma taxonomia preliminar de erros jurídicos com exemplos reais (um só classificador, ainda sem conferência humana); (v) um achado de método: o Ollama avalia só metade de `num_ctx`, e comparações de modelos locais sem conferir o tamanho da entrada ficam inválidas. **Escopo.** A comparação em dois estágios, com matriz de chunking e embeddings, não foi concluída (seção 6): o trabalho compara **geradores sobre uma busca fixa** e não afirma nada sobre chunking ou embeddings.

## 2. Trabalhos relacionados

Fontes conferidas na origem em 31/12/2026 (autores, ano e números citados). As referências completas estão no fim desta seção.

- **JurisTCU** (Fernandes et al., 2025): conjunto de recuperação sobre o TCU (Jurisprudência Selecionada, 150 consultas). Mede a busca em enunciados. Aqui medimos também a resposta, a citação e o erro, sobre o inteiro teor.
- **Alucinação em RAG jurídico**: um estudo com ferramentas jurídicas comerciais de RAG encontrou alucinação em mais de 17% das consultas (Magesh et al., 2025), apesar de os fornecedores anunciarem o contrário. Como uma pergunta com premissa falsa testa se o sistema recusa em vez de inventar, mantemos o tipo `premissa falsa` no Golden; não citamos literatura sobre o efeito da premissa falsa no erro; a recusa dos modelos nessas perguntas é medida na seção 7.
- **Juiz LLM**: juízes LLM concordam bem com preferências humanas em geral, mas têm vieses conhecidos (de posição, de verbosidade e de preferir o próprio estilo), e detectar alucinação em RAG com juiz LLM segue difícil (Zheng et al., 2023; Tamber et al., 2025). Justifica a ressalva da seção 8.
- **Chunking e busca**: chunking semântico não ganha de forma estável do corte simples, e o custo extra não se justifica (Qu et al., 2025). O ganho do reranqueamento depende do corpus e do modelo: em textos jurídicos longos houve casos de piora (CLERC), por isso não supomos o ganho no nosso corpus: o efeito do reranqueamento isolado não foi medido, pois falta a matriz de busca (seção 8.2).
- **Embeddings em português**: o ranking multilíngue de embeddings prevê o desempenho em português só de forma moderada (Spearman de 0,75 em 55 modelos, com intervalo de 0,54 a 0,89), e a maior divergência está na recuperação (MTEB-BR, 2026).
- **Avaliação de RAG**: RAGAS (Es et al., 2024), que mede fidelidade e correção factual por frase.

**Referências**

- Es, S.; James, J.; Espinosa-Anke, L.; Schockaert, S. RAGAS: Automated Evaluation of Retrieval Augmented Generation. EACL 2024 (demonstrações). arXiv:2309.15217.
- Fernandes, Ribeiro et al. JurisTCU: A Brazilian Portuguese Information Retrieval Dataset with Query Relevance Judgments. 2025. arXiv:2503.08379.
- Magesh, V.; Surani, F.; Dahl, M.; Suzgun, M.; Manning, C. D.; Ho, D. E. Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools. Journal of Empirical Legal Studies, 22, 2025. DOI 10.1111/jels.12413. arXiv:2405.20362.
- MTEB-BR: A Text Embedding Benchmark for Brazilian Portuguese. 2026. arXiv:2607.04581.
- CLERC: A Dataset for Legal Case Retrieval and Retrieval-Augmented Analysis Generation. 2024. arXiv:2406.17186.
- Qu, R.; Tu, R.; Bao, F. Is Semantic Chunking Worth the Computational Cost? Findings of NAACL 2025. arXiv:2410.13070.
- Tamber et al. Benchmarking LLM Faithfulness in RAG with Evolving Leaderboards. EMNLP 2025 (Industry). arXiv:2505.04847.
- Zheng, L. et al. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. NeurIPS 2023 (Datasets and Benchmarks). arXiv:2306.05685.

## 3. Corpus

Os dados vêm dos dados abertos do TCU: inteiro teor de acórdãos de licitações e contratos de 2021 a 2026, que cobre a transição da Lei 8.666 para a Lei 14.133. O corpus tem **4.903 acórdãos** e **41.806 chunks** (índice Qdrant de cerca de 514 MB). O pré-processamento converte HTML em parágrafos, marca o regime legal e separa as seções Relatório, Voto e Acórdão (`src/tcu_pactum/ingest/`).

**Limite que importa.** O recorte aceita o acórdão que cita a Lei 8.666 ou a Lei 14.133 no Voto ou no Acórdão. Isso deixa entrar acórdãos de pessoal que citam essas leis de passagem (205 de aposentadoria ou pensão), o que invalidou parte do gabarito de abstenção do Golden (seção 4). **Conferência humana (31/12/2026).** O revisor (Renê Estevam Deckers) conferiu 30 acórdãos sorteados do corpus (5 por ano, semente fixa), lendo o HTML original ao lado do texto extraído (`docs/CONFERENCIA_CORPUS.md`, respostas em `data/avaliacao/amostra_corpus_conferencia.json`). **Extração:** 30 de 30 corretas, sem perda de trecho nem restos de HTML; a razão entre o texto extraído e o HTML sem tags foi 1,00 nas três seções em todos os casos. Com 0 erros em 30, o limite superior da taxa de erro de extração é de cerca de 11% (intervalo de Wilson de 95%), então a amostra mostra que a extração raramente falha, não que nunca falha. **Recorte:** 29 de 30 tratavam de licitação ou contrato; 1 (3%, intervalo de 95% de 0,6% a 16,7%) não, uma tomada de contas de convênio que entrou porque o sumário cita fraude à licitação. Isso é compatível com os 205 acórdãos de aposentadoria ou pensão do recorte (4% do corpus), mas a amostra é pequena para estimar a taxa com precisão.

## 4. Golden Dataset

**Construção.** Candidatos gerados por LLM a partir dos enunciados da Jurisprudência Selecionada, triagem pelo juiz Claude Opus 4.5 e revisão humana. O funil do piloto foi 153 candidatos, 20 triados, 14 aceitos, 10 assinados.

**Dois níveis.** O `golden_v0` tem 125 pares: **64 ouro** (assinados por humano) e **61 prata** (aceitos só pelo Opus, sem revisão humana). O veredicto do Opus não depende da busca, para não inflar o Recall; a posição do acórdão de suporte nos 30 trechos é calculada à parte. **Todos os resultados são reportados separando ouro e prata.** Os experimentos de geração desta versão usam os **51 pares ouro** que existiam em 20/12; os 13 pares ouro acrescentados depois são 10 de abstenção (`sem_respaldo`) e 3 `multi_hop` editados em 29/12. **Atenção a dois pares dos 51:** `sem_respaldo-005` e `sem_respaldo-014` eram abstenção em 20/12 e, ao conferir a busca em 28/12, mostraram ter resposta na base; viraram `busca_direta` com resposta de referência (redigida por Claude Code e ainda sem leitura integral do acórdão pelo revisor). As 8 respostas dos modelos a esses dois pares foram **julgadas de novo** em 29/12 (`gpt-6.3-astra`, US$ 0,31, gabarito novo; no 005 o juiz viu a pergunta original que os modelos responderam), e as tabelas de geração desta versão **já as contam**: 49 pares sem abstenção (os 2 `sem_respaldo` que ficaram, 007 e 015, são os de abstenção). Duas notas mudaram muito: o GPT 5.2 foi de 10 para 0 no 005 e o Gemma 3 de 8 para 0 no 014, ambos por abstenção indevida. A nota média de cada modelo mudou até 0,2 e a ordem não mudou. A busca foi recalculada com 49 pares a partir dos 30 trechos gravados (Recall@30 de 0,82 para 0,83). Fora dessa atualização ficam a taxonomia de erros (seção 8: as 204 respostas e as 55 com nota até 5, sem os `sem_respaldo`) e as comparações sem reranker e com 50 chunks, que seguem nos 47 pares de 20/12. As notas novas estão em `data/avaliacao/juiz_gpt-6.3-astra_reavaliacao_005_014_k30.jsonl`. O par `sem_respaldo-010` saiu do Golden: a base não o responde.

| Nível | Busca direta | Multi-hop | Evolução | Fora de escopo | Total |
|---|:---:|:---:|:---:|:---:|:---:|
| Ouro | 18 | 22 | 8 | 16 | 64 |
| Prata | 39 | 11 | 0 | 11 | 61 |

**Qualidade da prata.** Uma amostra estratificada de 20 pares da prata, revisada por humano contra o enunciado de origem, teve 0 rejeitados, 15 mantidos e 5 editados. A taxa de edição é de 25% (intervalo de 95% de 11% a 47%). Em 5 dos 16 sem os `sem_respaldo`, a formulação tinha defeito que só a revisão humana pegou. Numa conferência posterior dos 14 `multi_hop` da prata, uma triagem preliminar sugeriu editar 3, por juntar o contexto de um acórdão com o de outro (`docs/TRIAGEM_MULTI_HOP.md`); os 3 foram reescritos em 29/12 e passaram a ouro. O juiz Opus havia dado nota 8 a um deles. A prata portanto **não é gabarito validado**.

**O que a revisão humana corrigiu.** Evolução: o gerador junta dois acórdãos sem relação e inventa uma mudança de entendimento; 18 dos 21 pares da fila saíram, e ficaram 8, todos ouro. Pares com pergunta que inverte o enunciado, troca de conceito (orçamento por BDI) e efeito atribuído ao acórdão errado (`busca_direta-028`, `multi_hop-014`, `multi_hop-028`). Os 15 pares `sem_respaldo` (abstenção fixa, sem acórdão de suporte) tinham sido aceitos sem conferir a busca. Conferindo contra os 30 trechos, 12 mantêm a abstenção e 2 têm resposta na base e aguardam correção (`docs/TRIAGEM_SEM_RESPALDO_OURO.md`); um terceiro caso está em dúvida.

Os pares 005, 014 e os 3 `multi_hop` reescritos (006, 011, 034) tiveram a resposta de referência redigida por Claude Code em 29/12/2026 a partir dos trechos dos acórdãos. Em 31/12/2026 o revisor (Renê Estevam Deckers) conferiu os trechos do roteiro `docs/CONFERENCIA_REESCRITOS.md`, aprovou os cinco e ajustou no 014 a última frase, para que a comparação valha só entre os dois acórdãos citados. O par 010 saiu do Golden.

**Viés declarado.** O Opus triou o Golden, e o juiz das notas dos geradores é o `gpt-6.3-astra`, da OpenAI, a mesma empresa de um dos modelos avaliados (seção 8).

## 5. Pipeline e assistente

- **Chunking** estrutural: 400 tokens, 50 de sobreposição, cabeçalho contextual com número, colegiado, data e seção.
- **Busca** híbrida: BM25 mais denso (BGE-M3), fusão por RRF, filtros de metadados extraídos da pergunta, reranqueamento com `bge-reranker-v2-m3`, **K = 30** na produção.
- **Geração**: prompt de sistema com instrução de abstenção e citação no formato `Acórdão N/AAAA-Colegiado`. Clientes para Ollama, OpenAI, Maritaca e Anthropic.
- **Assistente**: FastAPI com SSE e interface React, mais um painel de métricas. É demonstração, não resultado.

Figuras prontas em `docs/assets/` (`pipeline.svg`, `infra.svg`, `avaliacao.svg`).

## 6. Desenho experimental

**O que foi feito.** Uma configuração de busca (a de produção) e quatro geradores sobre os mesmos 30 trechos: Qwen 3 14B e Gemma 3 12B (Ollama, RTX 4090, `num_ctx` 32768), Sabiá 4 (Maritaca) e GPT 5.2 (OpenAI). O Gemma 2 9B ficou fora da comparação porque a janela de 8k não comporta os 30 trechos.

**Métricas.** Recuperação: Recall@K, Hit@K e MRR no nível do acórdão. Geração: nota 0 a 10 do juiz (lê os chunks inteiros dos acórdãos citados e dos do gabarito, sem saber o modelo), precisão e revocação de citação, abstenção, latência e custo.

**O que não foi feito.** O plano original previa uma matriz de chunking × embeddings × recuperação (estágio 1) e três rodadas completas nos modelos locais (estágio 2). **A matriz não foi rodada**; só a configuração de produção foi medida. **As três rodadas foram trocadas por uma medição mais barata**: regerar as 51 respostas de cada modelo local e comparar com as gravadas (seção 8.2, item 5), porque com temperatura 0 quase nada muda. Por isso o trabalho declara que compara **geradores sobre uma busca fixa** e não faz afirmação sobre chunking ou embeddings.

**Regra de reprodutibilidade.** Gravar `num_ctx` e `tokens_entrada` por resposta e conferir, a cada rodada, que a entrada não veio truncada (seção 8, item 1). Os scripts gravam os dois campos; a recusa automática da rodada truncada **não foi implementada**, e a conferência é feita à mão.

## 7. Resultados

### 7.1 Recuperação

Rota de produção (híbrida, reranqueamento, 30 trechos), no nível do acórdão. Fonte: `data/avaliacao/recall_golden_v0_ouro.json` e `recall_golden_v0_prata.json`.

| Nível | Pares com gabarito | Recall@10 | Recall@30 | Hit@30 | MRR |
|---|:---:|:---:|:---:|:---:|:---:|
| Ouro | 49 | 0,74 | 0,83 | 0,94 | 0,66 |
| Prata | 64 | 0,81 | 0,88 | 0,94 | 0,61 |

| Tipo (ouro) | Pares | Recall@10 | Recall@30 | Hit@30 |
|---|:---:|:---:|:---:|:---:|
| Busca direta | 18 | 0,94 | 0,94 | 0,94 |
| Multi-hop | 19 | 0,66 | 0,82 | 0,95 |
| Evolução | 8 | 0,50 | 0,50 | 0,88 |
| Premissa falsa | 4 | 0,75 | 1,00 | 1,00 |

**Evolução é o ponto fraco da busca.** Em 7 de 8 pares o acórdão antigo (Lei 8.666) fica fora dos 30 trechos. Em 6, o filtro de regime extraído da pergunta (que cita a Lei 14.133) o exclui; sem o filtro ele continua fora, pelo vocabulário. O reranqueamento mantém o Recall@30 (0,81 para 0,82) e melhora o MRR (0,59 para 0,64), na rodada de 20/12 com 47 pares ouro. A prata fica acima do ouro porque o ouro concentra multi-hop e todo o tipo evolução, os mais difíceis.

**Caso de borda.** No `multi_hop-004` (piloto) o acórdão 469/2026 está no índice, mas o texto não traz as palavras da pergunta. Duas correções testadas fora da produção salvam um acórdão e perdem outro.

### 7.2 Geração

Quatro geradores, 51 pares ouro, 204 respostas, mesma busca de 30 trechos. Juiz `gpt-6.3-astra`, esforço `low`. Citação com precisão e revocação no nível do acórdão (já com o extrator corrigido, seção 8, item 4).

| Gerador | Nota | Busca direta (18) | Multi-hop (19) | Evolução (8) | Premissa falsa (4) | Citação (prec. / rev.) | Latência |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| GPT 5.2 | **8,1** | 7,6 | 8,2 | 7,8 | 10 | 0,51 / 0,65 | 5,8 s |
| Sabiá 4 | 7,6 | 7,8 | 7,6 | 7,1 | 9,2 | 0,46 / 0,68 | 3,7 s |
| Qwen 3 14B | 6,3 | 7,4 | 5,2 | 5,6 | 8,5 | 0,47 / 0,54 | 12,3 s |
| Gemma 3 12B | 5,4 | 5,4 | 5,0 | 5,4 | 6,5 | 0,26 / 0,47 | 7,6 s |

Diferenças pareadas nos 49 pares sem os 2 `sem_respaldo` de abstenção, com IC 95% por bootstrap: GPT − Sabiá 0,35 (−0,35 a 1,00), **empate**; Sabiá − Qwen 1,37 (0,67 a 2,10); Qwen − Gemma 3 1,00 (0,27 a 1,76).

**Leitura.** Dois grupos: GPT e Sabiá no alto, empatados; Qwen e Gemma 3 abaixo. Na busca direta o Qwen fica perto as APIs (7,4 contra 7,6 e 7,8); a queda dos modelos locais vem de multi-hop e evolução, que exigem juntar dois acórdãos. Essa ordem vem do juiz automático; a amostra cega de 16 respostas com nota humana não a confirmou (seção 8.2, item 2). Os quatro recusaram a premissa nas 4 perguntas de premissa falsa. O Gemma 3 se absteve em 4 de 45 perguntas que tinham resposta.

**Citação.** Depois de corrigir o extrator, o GPT empata com o Sabiá na revocação (0,65 e 0,68). Antes da correção o extrator ignorava citações em negrito (`Acórdão **547/2026-Plenário**`) e subestimava o GPT (revocação 0,46).

**Custo por mil consultas.** Calculado por `scripts/custo_por_mil.py` a partir dos tokens e da latência medidos nas 51 respostas de cada gerador (média por consulta), sem repetir nenhuma chamada. Os preços das APIs foram lidos em fontes públicas em 29/12/2026 e valem como estimativa: GPT 5.2 a US$ 1,75 por milhão de tokens de entrada e US$ 14,00 de saída (agregadores de preço; a página da OpenAI não veio legível); Sabiá 4 a R$ 5,00 e R$ 20,00 (página de preços da Maritaca), convertidos a R$ 5,50 por dólar. Os dois modelos locais contam só a energia da RTX 4090, com **350 W durante a geração e tarifa de R$ 0,90/kWh, que são suposições nossas, não medições**.

| Gerador | Tokens de entrada | Tokens de saída | Custo por mil consultas (US$) | Custo por mil consultas (R$) | Observação |
|---|:---:|:---:|:---:|:---:|---|
| GPT 5.2 | 18.898 | 388 | 38,51 | 212 | API |
| Sabiá 4 | 23.587 | 329 | 22,64 | 125 | API; conta mais tokens de entrada que o GPT para os mesmos 30 trechos (cada fornecedor usa o seu tokenizador) |
| Qwen 3 14B | 23.608 | 343 | 0,20 | 1,10 | só energia |
| Gemma 3 12B | 20.852 | 295 | 0,12 | 0,66 | só energia |

O custo das APIs vem quase todo da entrada: os 30 trechos somam de 19 a 24 mil tokens por consulta, contra 300 a 400 de saída. Os descontos de lote (cerca de metade nos dois fornecedores) e de cache de entrada não entram. Os modelos locais ficam duas ordens de grandeza abaixo, mas a conta deixa de fora a compra da GPU, o servidor e a manutenção. Como ordem de grandeza, a diferença entre o GPT 5.2 e o Qwen é de cerca de R$ 0,21 por consulta, de modo que cada R$ 10.000 gastos em hardware se pagam depois de uns 47 mil consultas, **se** a qualidade menor do Qwen (nota 6,3 contra 8,1, e 5,2 contra 8,2 em multi-hop) for aceitável. Com o Sabiá 4 a diferença é de cerca de R$ 0,12 por consulta. O ponto de equilíbrio, em consultas, é o investimento dividido por essa diferença (dólar a R$ 5,50, energia dos modelos locais já descontada):

| Investimento em hardware (hipótese) | Contra o GPT 5.2 (R$ 0,21 por consulta) | Contra o Sabiá 4 (R$ 0,12 por consulta) |
|---|---:|---:|
| R$ 10.000 | 47 mil | 81 mil |
| R$ 20.000 | 95 mil | 162 mil |
| R$ 40.000 | 190 mil | 324 mil |

Os valores de investimento são hipóteses, não preços levantados, e valem para um órgão que precise comprar hardware. **Neste trabalho o hardware é a RTX 4090 que a equipe já tinha**, então o investimento extra é zero e o custo dos modelos locais se reduz à energia da tabela anterior (US$ 0,12 a 0,20 por mil consultas). A conta não inclui servidor, manutenção nem a hora da equipe, e não corrige a diferença de qualidade. Como não há investimento a recuperar, o volume de consultas deixa de ser o ponto de decisão: o que decide é a qualidade aceitável para o risco do uso.

**RAGAS nos pares ouro (29/12/2026).** Rodamos o RAGAS (fidelidade e correção factual, prompts em português) nas 204 respostas, com o **GPT 5.2 como juiz**. Não foi o Opus das rodadas antigas, porque o saldo da Anthropic não cobria (US$ 41 a 48 contra cerca de US$ 21 aqui); por isso esta série **não se compara direto** com o piloto e os 153 candidatos, e o GPT 5.2 julga também as respostas do próprio GPT 5.2. As médias excluem as abstenções (quem não afirma nada não tem o que checar) e os 2 pares de abstenção correta:

| Modelo | Respostas avaliadas | Abstenções | Fidelidade | Correção factual |
|---|---|---|---|---|
| GPT 5.2 | 44 | 5 | 0,93 | 0,33 |
| Sabiá 4 | 45 | 4 | 0,84 | 0,32 |
| Qwen 3 14B | 44 | 5 | 0,86 | 0,36 |
| Gemma 3 12B | 41 | 8 | 0,80 | 0,29 |

A fidelidade repete a ordem da nota do juiz: GPT 5.2 no alto, Gemma 3 embaixo, e Qwen 3 e Sabiá 4 no meio, quase empatados (0,86 e 0,84). A distância entre os grupos é menor aqui do que na nota de 0 a 10. A correção factual **não separa os modelos** (0,29 a 0,36, o Qwen 3 até na frente), porque pune o que a resposta diz a mais ou a menos que a referência, e as respostas dos modelos são mais longas que as de referência; ela é baixa para todos e vai de 0,13 (GPT 5.2 em evolução) a 0,51 (Qwen 3 em busca direta). As duas métricas têm correlação moderada com a nota do juiz (Pearson 0,46 em 177 respostas), ou seja, medem coisas diferentes. Conclusão prática: a fidelidade confirma a ordem principal; a correção factual não deve ser usada sozinha para escolher modelo. O custo do RAGAS foi de US$ 21,58 e saiu da OpenAI.

**Limite.** O RAGAS nos pares ouro usa um juiz diferente do piloto e dos candidatos (GPT 5.2 contra Opus). Repetição dos modelos locais: ver seção 8.2, item 5 (Gemma 3 51 de 51 idênticas; Qwen 3 47 de 51).

## 8. Taxonomia de erros e ameaças à validade

### 8.1 Taxonomia

Fonte: `docs/TAXONOMIA_ERROS.md`. As citações foram classificadas por código nas 204 respostas; o conteúdo, à mão, nas 55 respostas com nota até 5 (sem os `sem_respaldo`).

| Cód. | Erro | Exemplo |
|---|---|---|
| M1 | Atribuição indevida: tese que o trecho do acórdão não sustenta | `multi_hop-003` |
| M2 | Omissão do acórdão ou da tese central | `multi_hop-004` |
| M3 | Inversão da tese | `multi_hop-002` |
| M4 | Generalização (posição de um relator vista como consolidada) | `evolucao-018` |
| M5 | Regime ou vigência (mistura Lei 8.666 e 14.133) | `multi_hop-038` |
| M6 | Confusão de conceitos | `multi_hop-004` |
| M7 | Abstenção indevida | `multi_hop-020` |

| | Gemma 3 | GPT 5.2 | Qwen 3 | Sabiá 4 |
|---|:---:|:---:|:---:|:---:|
| Respostas com nota ≤ 5 (de 51) | 25 | 5 | 18 | 7 |
| M1 atribuição indevida (principal) | 8 | 5 | 8 | 3 |
| M3 inversão da tese (principal) | 4 | 0 | 5 | 0 |
| Citação sem origem (possível invenção) | 3 | 0 | 0 | 0 |

**Achados.** (1) O erro dominante é a atribuição indevida, nos quatro modelos: 24 das 55 respostas ruins. Citar o acórdão certo não prova que a afirmação está nele. (2) A inversão da tese só ocorre nos modelos locais (9 casos). (3) **Citação inventada de verdade é rara**: 3 respostas, todas do Gemma 3. A maior parte das citações a acórdãos fora do corpus são precedentes antigos que um trecho menciona; o corpus é um recorte, e não estar nele não prova invenção. (4) Evolução e multi-hop têm mais respostas ruins que busca direta.

**Conferência humana (31/12/2026).** O revisor (Renê Estevam Deckers) conferiu 15 das 55 respostas, sorteadas por categoria (5 de M1, 3 de M3, 2 de M2, 2 de M4, 1 de M5, 1 de M6 e 1 de M7), lendo a pergunta, a referência, a resposta e o motivo do juiz. **Concordou com a categoria principal em 12 das 15 (80%)** e corrigiu 3: em `busca_direta-003` (Gemma 3) de M3 para M2, em `multi_hop-004` (Gemma 3) de M2 para M3 e em `busca_direta-018` (Gemma 3) de M5 para M6. As 5 de M1 foram todas confirmadas. Nas discordâncias, a dúvida era qual erro pesa mais (omitir a tese central, inverter a conclusão ou confundir conceitos), não se a resposta estava errada. As categorias das 15 foram atualizadas em `data/avaliacao/taxonomia_manual_golden_v0_ouro.jsonl` (campos `conferido_por_humano` e `principal_antes`). As contagens de M1 e M3 da tabela não mudam.

**Limite.** A classificação foi feita por Claude Code, a partir do motivo que o juiz deu, e o mesmo juiz deu as notas. Só 15 das 55 respostas (27%) foram conferidas por um humano, por um só revisor; as outras 40 seguem com a categoria dada por Claude Code. **[RODAR]** Conferir as 40 restantes ou, no mínimo, uma segunda amostra por outro revisor.

### 8.2 Ameaças à validade

1. **Truncamento silencioso do contexto.** O prompt com 30 trechos tem cerca de 23 mil tokens. No Ollama, com `num_ctx` 16384 o Qwen avaliou 8.194 tokens e o Gemma 2, com 8192, avaliou 4.099; só com 32768 o prompt entrou inteiro. A primeira rodada do Qwen estava truncada, e ao refazer a citação foi de 0,06 para 0,48 e a nota de 4,0 para 5,7. Dois pontos medidos não provam a regra "metade de `num_ctx`"; antes de afirmar, testar outros valores e registrar a versão do Ollama. **A lição vale para quem compara modelos locais: conferir `tokens_entrada`.**
2. **Juiz único e circular.** O Opus triou o Golden; as notas dos geradores vêm do `gpt-6.3-astra`, da OpenAI, que avalia o GPT 5.2. Pode favorecer o próprio estilo mesmo sem ver o nome do modelo. O viés poderia trocar a ordem entre GPT e Sabiá, que já empatam, não separar o topo dos locais. Para testar isso, o Claude Opus 4.5 (Anthropic, outra família) julgou as mesmas 204 respostas, no mesmo formato cego (custo de US$ 8,13). Ele é mais generoso: média 7,9 contra 6,9 do `gpt-6.3-astra`, e as notas diferem em até 1 ponto em 57% das respostas (erro absoluto médio de 1,6). A correlação é boa (Pearson 0,72, Spearman 0,71). Por modelo, GPT 5.2, Sabiá 4, Qwen 3 e Gemma 3 ficam em 8,5, 8,7, 7,4 e 7,0 com o Opus, contra 8,1, 7,7, 6,3 e 5,4 com o outro juiz. A ordem dos dois locais e a separação entre o grupo de cima e o de baixo se mantêm; GPT 5.2 e Sabiá 4 trocam de posição, o que confirma o empate. O Opus aproxima os quatro (o Gemma 3 sobe 1,6 ponto), então a distância entre os grupos é menor com ele. **Amostra cega com nota humana (31/12/2026).** Um revisor humano (Renê Estevam Deckers) deu nota de 0 a 10 a 16 respostas sorteadas (4 por modelo, sem `sem_respaldo`, sem ver nota nem motivo dos juízes), comparando com a resposta de referência e os acórdãos de suporte (`data/avaliacao/amostra_humana_notas.jsonl`). **Não houve concordância.** Média humana 6,25, contra 6,81 do `gpt-6.3-astra` e 7,88 do Opus. Correlação de Pearson com o humano de −0,04 para o `gpt-6.3-astra` e −0,38 para o Opus; Spearman de −0,05 e −0,41; erro absoluto médio de 2,6 e 2,9; só 6 e 4 das 16 notas ficam a até 1 ponto. Por modelo, a média humana foi 5,5 (GPT 5.2), 5,8 (Sabiá 4), 6,5 (Qwen 3) e 7,3 (Gemma 3), a ordem oposta à dos juízes (astra: 9,5, 6,5, 6,8 e 4,5). Os maiores desencontros: três respostas do GPT 5.2 que o `gpt-6.3-astra` avaliou com 9 ou 10 e o humano com 4 ou 5, e uma do Gemma 3 com 3 contra 9. **Limite da leitura:** são 16 respostas de um só revisor, com a amostra pequena demais para estimar a correlação com precisão, e as razões das discordâncias não foram investigadas (pode ser diferença de critério do humano, como peso menor a respostas longas, ou erro do juiz). O resultado não autoriza dizer que o juiz concorda com um humano; a ordem entre os geradores (GPT e Sabiá acima de Qwen e Gemma 3) deve ser lida como **não confirmada** por avaliação humana. **[RODAR]** Segundo revisor e amostra maior (por exemplo 50 respostas) para separar o critério humano do erro do juiz.
3. **O desenho do juiz muda a conclusão.** O juiz antigo via só 240 caracteres por acórdão e achatava as notas (todas perto de 6); com os chunks inteiros o GPT foi de 5,9 para 8,6 no piloto.
4. **O extrator de citações estava incompleto** e subestimava o GPT. Corrigido em 28/12/2026 e coberto por teste; os números deste relatório já usam o extrator corrigido.
5. **Tamanho amostral e uma só rodada por modelo.** 51 pares ouro por modelo, uma rodada de juiz. Para medir o quanto uma segunda rodada mudaria, geramos de novo as 51 respostas de cada modelo local, com o mesmo contexto e temperatura 0 (`scripts/medir_repeticao.py`, sem chamar o juiz): o **Gemma 3 repetiu as 51 respostas idênticas** e o **Qwen 3 repetiu 47 de 51**. As 4 do Qwen que mudaram foram `busca_direta-005`, `multi_hop-003`, `multi_hop-005` e `multi_hop-008`, com semelhança de texto de 0,60, 0,62, 0,85 e 0,29. Num teste anterior com 5 respostas, `busca_direta-003` também mudou e, na rodada completa, saiu idêntica: o Qwen não é estritamente determinístico, mesmo com temperatura 0. Conclusão: com temperatura 0, a variação entre rodadas é pequena (cerca de 8% das respostas do Qwen e nenhuma do Gemma 3), e a nota dos geradores não deve mudar de forma que altere a ordem dos grupos. **Efeito na nota.** Julgamos as 4 respostas do Qwen que mudaram, com o mesmo juiz (`gpt-6.3-astra`, US$ 0,21): três mantiveram a nota (8, 3 e 9) e `multi_hop-008` foi de 5 para 9. A média do Qwen nos 51 pares passa de 6,28 para 6,35, uma diferença de 0,08, bem menor que a distância para o Gemma 3 (0,8) e para o Sabiá (1,3); a ordem dos grupos não muda. **Limite:** a nota do `multi_hop-008` mostra que, quando uma resposta muda, a nota pode mudar muito; a conclusão vale só para temperatura 0 (a configuração usada), não para uso com temperatura maior, e a tabela da seção 7.2 continua com a primeira rodada.
6. **Prata sem revisão.** Os resultados de geração não usam a prata.
7. **Recorte do corpus** deixa entrar acórdãos de pessoal (seção 3).
8. **Prompts do RAGAS** traduzidos automaticamente, sem revisão humana.
9. **Versões mudam.** O Opus 4.5 sai em 22/01/2027; registrar versão e data das rodadas.
10. **Sem validação externa.** A validação por especialistas é extensão futura.

## 9. Guia prático para a Administração Pública

Orientação para quem pensa em adotar um assistente desse tipo num órgão. Vale para esta base (acórdãos de licitações e contratos, 2021 a 2026) e para estes modelos; não foi validada por especialistas.

1. **Peça sempre a citação e confira o acórdão.** Citar o acórdão certo não prova que a afirmação está nele: a atribuição indevida de tese foi o erro principal nos quatro modelos (24 das 55 respostas ruins), e o juiz automático nem sempre a pega. Use a resposta como pista para ler o acórdão, não como parecer.
2. **Desconfie das perguntas que juntam duas decisões.** Em busca direta o Qwen 3 14B fica perto das APIs (7,4 contra 7,6 e 7,8); quando a resposta exige dois acórdãos cai para 5,2, contra 8,2. A pergunta sobre mudança de entendimento ao longo do tempo é a mais difícil também para a busca: em 7 de 8 casos o acórdão antigo (Lei 8.666) fica fora dos 30 trechos.
3. **Modelo local ou API depende do volume e do risco.** A API custa de US$ 23 a US$ 38 por mil consultas, quase tudo por causa dos 19 a 24 mil tokens de entrada; o modelo local custa centavos de energia, sem contar a GPU e a manutenção. Com a diferença de cerca de R$ 0,21 por consulta, cada R$ 10.000 de hardware se pagam depois de uns 47 mil consultas. Para consulta interna de baixo risco, com conferência humana, o modelo local é defensável; para uso em que o erro custa caro, os dois grupos de API ficam à frente. Para quem já tem a GPU, como nós (uma RTX 4090), o custo extra é só a energia, e a decisão passa a ser de qualidade e risco; para quem precisa comprar, a tabela da seção 7.2 traz o ponto de equilíbrio por valor de hardware.
4. **Exija abstenção.** Os quatro modelos recusaram as perguntas de premissa falsa, mas o Gemma 3 deixou de responder 4 de 45 perguntas que tinham resposta na base. Teste a recusa com perguntas sem resposta antes de colocar em uso.
5. **Ao comparar modelos locais, confira o tamanho da entrada.** Com `num_ctx` menor que o prompt, o Ollama corta a entrada em silêncio (medimos 8.194 tokens com a janela de 16.384). Grave `tokens_entrada` em toda resposta.
6. **Os dados são um recorte.** Citar um acórdão fora do corpus não prova invenção (a maioria eram precedentes citados dentro de um trecho). Avalie com perguntas do seu próprio domínio.

## 10. Conclusão e trabalhos futuros

Mostramos, em 51 perguntas revisadas por humano sobre 4.903 acórdãos (49 com acórdão de gabarito na busca), que a busca de produção acha o acórdão certo em 94% dos casos nos 30 primeiros trechos, que dois grupos de geradores se separam por cerca de 1,4 ponto na nota do juiz, que os modelos locais custam duas ordens de grandeza menos por consulta e perdem o mais nas perguntas que juntam dois acórdãos, e que o erro dominante é atribuir ao acórdão uma tese que ele não traz. Os limites principais são o juiz único da mesma família de um dos modelos, uma só rodada de juiz por modelo (a repetição dos modelos locais com temperatura 0 mudou pouco, seção 8.2), a falta de concordância entre o juiz e a nota humana numa amostra de 16 respostas (correlação próxima de zero ou negativa, seção 8.2), a taxonomia conferida por humano em só 15 das 55 respostas e a ausência da matriz de busca; o custo de aquisição da GPU não entra na conta. Como trabalho futuro: ampliar o Golden até 250 pares, rodar a matriz de chunking e embeddings, validar com especialistas e estender a outros ramos do direito.

## Apêndices

- **A.** Prompts: sistema, juiz e RAGAS em português (`configs/prompts_ragas_pt/`).
- **B.** Configurações (`configs/*.yaml`) e commit de cada rodada.
- **C.** Exemplos de respostas por tipo de erro (`docs/TAXONOMIA_ERROS.md`).
- **D.** Custos em APIs, até 29/12/2026, somados dos tokens gravados em `data/` (preços do relatório; câmbio R$ 5,50/US$):
  - RAGAS: US$ 9,44 mais 4,07 no piloto (Opus) e US$ 21,58 nos 51 ouro (GPT 5.2, 29/12) = **US$ 35,09**.
  - Juiz Opus 4.5 nas respostas dos geradores: US$ 0,86 no piloto, US$ 2,96 nos 51 ouro (interrompido em 175 de 204 por falta de crédito) e US$ 8,13 na rodada completa de 29/12 (segundo juiz) = **US$ 11,95**.
  - Juiz `gpt-6.3-astra`: US$ 2,09 no piloto, US$ 9,15 nos 51 ouro, US$ 0,21 nas 4 respostas repetidas do Qwen e US$ 0,31 nas 8 respostas dos pares 005 e 014 refeitos = **US$ 11,76**.
  - Opus na triagem do Golden: US$ 0,63 nos 139 pares prata, US$ 0,07 no piloto e US$ 0,14 na revalidação = **US$ 0,85**.
  - Geração das respostas pelas APIs, todas as rodadas: GPT 5.2 com 1,19 milhão de tokens de entrada e 24 mil de saída = **US$ 2,42**; Sabiá 4 com 1,49 milhão e 20 mil = R$ 7,84 = **US$ 1,43**.
  - **Total: cerca de US$ 63,5** (R$ 349). Candidatos do Golden, Qwen e Gemma rodaram na GPU local, sem custo de API; a energia deles está na tabela de custo por mil consultas (suposição de 350 W e R$ 0,90/kWh).
- **E.** Como reproduzir: comandos do README.
