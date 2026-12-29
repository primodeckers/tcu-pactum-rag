# Esqueleto do relatório

Rascunho de 20/12/2026 para o relatório de **08/01/2027** (4,0 pts). Formato (ensaio ou artigo) ainda em aberto; a estrutura abaixo serve aos dois e é a de artigo.

Cada seção diz **o que já tem dado**, **onde está** e **o que falta**. Números do piloto valem para **10 pares** e não sustentam conclusão sobre modelos; entram como ilustração até o Golden chegar a ~100.

**Legenda:** ✅ tem material · 🟡 parcial · ⏳ falta rodar ou escrever

---

## Título provisório

*TCU-Pactum-RAG: um benchmark aberto de RAG para a jurisprudência do TCU, com modelos abertos em uma GPU contra APIs.*

---

## Resumo (≈ 150 palavras) — ⏳ escrever por último

Preencher, nesta ordem: problema (acórdãos longos, entendimento que muda; alucinação em RAG jurídico), o que foi construído (corpus de 4.903 acórdãos de 2021 a 2026, Golden Dataset, pipeline, assistente), como foi medido (Recall@K no acórdão, fidelidade e correção factual, exatidão da citação, abstenção, custo), o resultado principal (**só depois do Golden de ~100**) e o que fica aberto.

---

## 1. Introdução — 🟡

- **Problema.** Consultar acórdãos do TCU é trabalhoso: decisões longas (Relatório, Voto, Acórdão) e entendimento que muda com o tempo. Fonte: `README.md`, seção do problema.
- **Por que RAG, e por que medir.** RAG ancora a resposta, mas falta evidência em português de qual configuração funciona melhor em controle externo. Fonte: `docs/PROJETO.md` §1 e §8.
- **Pergunta de pesquisa.** Quais escolhas de chunking, embedding, recuperação e gerador dão a melhor precisão jurídica, a menor alucinação e o menor custo, e quanto um modelo aberto numa RTX 4090 fica atrás de uma API?
- **Contribuições (confirmar o que se sustenta no fim):** (i) Golden Dataset aberto; (ii) pipeline reprodutível; (iii) comparação empírica em dois estágios; (iv) taxonomia de alucinações jurídicas; (v) guia de adoção.
- ⏳ Escrever depois dos resultados, para não prometer o que não saiu.

## 2. Trabalhos relacionados — 🟡

Já há notas na `docs/PROJETO.md` §8. **Conferir cada referência na fonte antes de citar** (arXiv, versão, números), porque as notas foram escritas como guia interno, não como revisão.

| Tema | O que dizer | Nota |
|---|---|---|
| **JurisTCU** | Dataset de recuperação sobre o TCU (16.045 documentos da Jurisprudência Selecionada até 06/2023, 150 consultas). Mede busca em enunciado. A diferença: aqui medimos resposta, citação e alucinação no inteiro teor, de 2021 a 2026. | Pode servir de teste extra da busca (150 consultas). |
| **RAG jurídico e alucinação** | Taxas de alucinação em sistemas jurídicos; premissa falsa induz mais erro. | Justifica o tipo `premissa falsa` no Golden. |
| **Juiz LLM** | O juiz confirma o que o texto não diz; achar a ausência de respaldo é mais difícil que achar contradição. | Justifica medir a falsa confirmação do juiz (ainda não medida). |
| **Chunking e busca** | Chunking caro não ganha de forma estável do corte simples; reranker é o passo que mais sobe a qualidade. | Justifica o desenho do estágio 1. |
| **Embeddings em português** | Ranking multilíngue não prevê o desempenho em português (MTEB-PT, MTEB-BR). | Qwen3-Embedding ainda não entrou no estágio 1. |
| **Avaliação de RAG** | RAGAS (`Faithfulness`, `FactualCorrectness`). | Prompts traduzidos pelo Opus, sem revisão humana. |

## 3. Corpus e dados — ✅

- **Fonte:** dados abertos do TCU, licitações e contratos, 2021 a 2026, cobrindo a transição da Lei 8.666 para a 14.133.
- **Números:** 4.903 acórdãos, 41.806 chunks indexados, índice Qdrant de ~514 MB. Fonte: `web/public/metricas.json` (`corpus`).
- **Pré-processamento:** HTML para parágrafos, marcação do regime legal, seções Relatório, Voto e Acórdão. Código: `src/tcu_pactum/ingest/`.
- ⏳ **Falta:** versionar o corpus limpo (política: raw, processed e índices fora do Git); conferir uma amostra à mão e relatar a taxa de erro de extração.

## 4. Golden Dataset — 🟡 (dois níveis desde 20/12)

- **Construção.** Candidatos gerados por LLM a partir dos enunciados da Jurisprudência Selecionada (153 em `candidatos_v0`), triagem pelo juiz Opus com a busca de produção anexada, revisão humana e assinatura. Funil do piloto: **153 → 20 → 14 → 10**. Fonte: `data/golden/CURADORIA.md`.
- **Dois níveis (20/12).** `data/golden/golden_v0.jsonl` tem 126 pares: **51 ouro** (10 do piloto e 41 da revisão humana de 20/12, fila e amostra) e **75 prata** (aceitos só pelo Opus nos 139 candidatos restantes, US$ 0,63; campo `nivel`). O veredicto do Opus não depende da busca, para não inflar o Recall@K; a posição do suporte nos 30 chunks é calculada à parte (`suporte_nos_30`). Fonte: `data/golden/CURADORIA.md`.
- **Tipos de pergunta.** Ouro: busca direta 16, multi-hop 19, evolução 8, fora de escopo 8 (4 premissa falsa, 4 sem respaldo). Prata: busca direta 39, multi-hop 14, fora de escopo 22 (11 e 11). Os **15 `sem_respaldo`** têm a mesma resposta de abstenção, sem acórdão de suporte, e são todos de pessoal. **Corrigido em 21/12:** a base tem acórdãos de pessoal do mesmo tema e parte dessas perguntas tem resposta; os 15 estão em revisão e ficam fora das contas de abstenção. **Evolução:** o gerador junta acórdãos sem relação e inventa a mudança; 18 dos 21 da fila saíram, e os 8 que ficaram são todos ouro. Na fila, o Opus acertou as 11 rejeições; das 29 dúvidas, 17 foram aproveitadas.
- **Taxa de erro da prata.** No piloto, dos 14 pares que o humano revisou, 5 eram aceitos pelo Opus: o humano manteve 4, editou 1 e não rejeitou nenhum. Dos 8 que o Opus rejeitara, o humano manteve 1, editou 3 e rejeitou 4. Cinco pares aceitos é amostra pequena para estimar o erro da prata. A amostra de 20 da prata (`prata_amostra_revisao.jsonl`) deu 15 mantidos, 5 editados e 0 rejeitados: rejeição 0% (intervalo de 95% até 16%), edição 25% (11% a 47%). Só um tinha resposta errada (`busca_direta-042`); os outros eram de formulação.
- **Revisão.** Quem revisou, critérios de aceite e rejeição, e as quatro mudanças de veredicto após anexar a busca (rejeita para aceita). Está em `CURADORIA.md`.
- ⏳ **Falta:** gerar de novo os pares de evolução a partir de acórdãos com a mesma tese; publicar no Hugging Face com o README de método e os níveis marcados; opcional, concordância entre revisores (kappa). Resultados sempre separados em ouro e prata.
- ⚠️ **Viés a declarar:** o Opus triou o Golden e a prata não passou por humano. O juiz das notas dos geradores passou a ser o `gpt-6.3-astra` em 21/12 (o crédito da Anthropic acabou), da mesma empresa do GPT 5.2 avaliado. Dizer isso na seção 9.

## 5. Pipeline e assistente — ✅

- **Pipeline:** chunking estrutural (400 tokens, 50 de sobreposição, cabeçalho contextual com número, colegiado, data e seção), busca híbrida (BM25 + densa BGE-M3, fusão RRF), filtros por metadados extraídos da pergunta, rerank com `bge-reranker-v2-m3`, K = 30 na produção. Fonte: `docs/PROJETO.md` §6 (Fase 3) e `src/tcu_pactum/`.
- **Geração:** prompt de sistema com instrução de abstenção, citação no formato `Acórdão N/AAAA-Colegiado`. Clientes Ollama, OpenAI, Maritaca e Anthropic.
- **Assistente:** FastAPI com SSE e interface React. Entra como demonstração, não como resultado.
- 🧩 Figuras prontas: `docs/assets/pipeline.svg`, `infra.svg`, `avaliacao.svg`.

## 6. Desenho experimental — 🟡

- **Dois estágios.** Estágio 1: recuperação, sem gerar respostas. Estágio 2: fixar as 1 ou 2 melhores buscas e comparar geradores. Motivo: a busca limita o resto.
- **Geradores:** Qwen 3 14B e Gemma 3 12B (Ollama, RTX 4090, `num_ctx` 32768); Sabiá 4 (Maritaca); GPT 5.2 (OpenAI). O Gemma 2 9B ficou fora por janela de 8k.
- **Métricas** (definições em `docs/PROJETO.md` §6, Fase 4):
  - recuperação: Recall@K, Hit@K e MRR, no nível do acórdão;
  - geração: fidelidade e correção factual (RAGAS, 0 ou 1 por frase), exatidão da citação (precisão, revocação, citação ambígua, fora do contexto, inexistente);
  - segurança: alucinação por afirmação e por resposta, abstenção correta e indevida;
  - viabilidade: latência e custo por mil consultas;
  - confiabilidade: conferência manual de uma amostra do juiz.
- **Juiz:** Claude Opus 4.5 via API. ⚠️ O modelo entra em fim de vida em 22/01/2027; registrar a versão e a data das rodadas.
- **Regra de reprodutibilidade** (nova, 20/12): gravar `num_ctx` e `tokens_entrada` por resposta e recusar a rodada se a entrada vier truncada. Ver seção 9.
- ⏳ **Falta:** executor de experimentos com salvamento parcial e retomada; definir número de rodadas por modelo (recomendo no mínimo 3 nos locais); registrar commit, versão do Golden e versão dos modelos em cada rodada.

## 7. Resultados

### 7.1 Estágio 1 · recuperação — 🟡 (Golden v0 medido; falta a matriz)

Golden v0 (20/12), rota de produção (híbrida + reranker, 30 chunks), no acórdão. Fonte: `data/avaliacao/recall_golden_v0_ouro.json` e `recall_golden_v0_prata.json`.

| Nível | Pares com gabarito | Recall@10 | Recall@30 | Hit@30 | MRR |
|---|:---:|:---:|:---:|:---:|:---:|
| Ouro | 47 | 0,73 | 0,82 | 0,94 | 0,64 |
| Prata | 64 | 0,81 | 0,88 | 0,94 | 0,61 |

| Tipo (ouro) | Pares | Recall@10 | Recall@30 | Hit@30 |
|---|:---:|:---:|:---:|:---:|
| Busca direta | 16 | 0,94 | 0,94 | 0,94 |
| Multi-hop | 19 | 0,66 | 0,82 | 0,95 |
| Evolução | 8 | 0,50 | 0,50 | 0,88 |
| Premissa falsa | 4 | 0,75 | 1,00 | 1,00 |

- **Evolução é o ponto fraco da busca:** em 7 de 8 pares o acórdão antigo (8.666) fica fora dos 30 chunks. Em 6, o filtro de regime extraído da pergunta (que cita a Lei 14.133) o exclui; sem o filtro ele continua fora, pelo vocabulário. É um achado para a discussão (seção 8).
- Reranker: Recall@30 quase igual (0,81 → 0,82), MRR 0,59 → 0,64 nos ouro e 0,45 → 0,61 na prata. Com 50 chunks, Recall@30 0,86 e Hit@30 0,98 nos ouro.
- Prata acima do ouro: o ouro concentra multi-hop e todo o tipo evolução, que são os mais difíceis.

Dados do piloto, n = 10, em `data/avaliacao/recall_piloto_v0.json`:

| Variante | Recall@10 | Hit@10 | MRR |
|---|:---:|:---:|:---:|
| Baseline (híbrida) | 0,60 | 0,70 | 0,449 |
| Com expansão de consulta | 0,75 | 0,80 | 0,478 |
| Rerank do top 30 | 0,70 | 0,70 | 0,446 |
| Produção (híbrida + rerank, K = 30, sem expansão) | 0,60 | 0,70 | 0,446 |

- Na produção: Hit@30 = 0,90 e Recall@30 = 0,85.
- **Caso de borda (469/2026-Plenário):** o acórdão está no índice, mas o texto não traz as palavras da pergunta (certidão de acervo técnico, Crea). Duas correções testadas fora da produção, cada uma salva um acórdão e perde outro. Em `docs/PROJETO.md`, limitações do estágio 1.
- ⏳ **Falta:** rodar a matriz (chunking fixo, estrutural e semântico × BGE-M3, E5 e Qwen3-Embedding × BM25, densa e híbrida × com e sem rerank) no Golden v0, com intervalo de confiança; testar a correção do filtro de regime nas perguntas de evolução; opcional, as 150 consultas do JurisTCU.

### 7.2 Estágio 2 · geração — 🟡 (51 ouro com juiz corrigido; falta RAGAS e a amostra cega do juiz)

**Geradores nos 51 ouro, juiz corrigido (20 e 21/12/2026).** Quatro geradores com o contexto inteiro (Qwen 3 14B e Gemma 3 12B com `num_ctx` 32768, Sabiá 4, GPT 5.2), busca de produção com 30 chunks, 204 respostas (`scripts/avaliar_geradores_piloto.py golden ouro`). Juiz `gpt-6.3-astra`, esforço de raciocínio `low` (`scripts/julgar_respostas.py`). O juiz antigo, do Opus, via só os primeiros 240 caracteres de um chunk por acórdão e reclamava que o trecho “só traz a ementa”; o novo lê os chunks inteiros dos acórdãos citados e dos do gabarito e não sabe qual modelo respondeu.

| Gerador | Nota | Busca direta (18) | Multi-hop (19) | Evolução (8) | Premissa falsa (4) | Citação (prec. / rev.) | Latência |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| GPT 5.2 | **8,1** | 7,6 | 8,2 | 7,8 | 10 | 0,51 / 0,65 | 5,8 s |
| Sabiá 4 | 7,6 | 7,8 | 7,6 | 7,1 | 9,2 | 0,46 / 0,68 | 3,7 s |
| Qwen 3 14B | 6,3 | 7,4 | 5,2 | 5,6 | 8,5 | 0,47 / 0,54 | 12,3 s |
| Gemma 3 12B | 5,4 | 5,4 | 5,0 | 5,4 | 6,5 | 0,26 / 0,47 | 7,6 s |

- **Diferenças pareadas** nos 49 pares sem os 2 `sem_respaldo` de abstenção, com IC 95% por bootstrap: GPT − Sabiá 0,35 (−0,35 a 1,00), **empate**; Sabiá − Qwen 1,37 (0,67 a 2,10); Qwen − Gemma 3 1,00 (0,27 a 1,76).
- **Leitura.** Dois grupos: GPT e Sabiá no alto, empatados; Qwen e Gemma 3 abaixo. Na busca direta o Qwen fica perto os de API (7,4 contra 7,6 e 7,8); a queda dos locais vem de multi-hop e evolução, que pedem juntar dois acórdãos. O erro que mais derruba a nota é atribuir a um acórdão uma tese que o trecho dele não sustenta. O Gemma 3 se absteve em 4 de 45 perguntas que tinham resposta.
- **Premissa falsa:** os quatro recusaram a premissa nas 4. A abstenção nos `sem_respaldo` não conta: o gabarito desses pares está em revisão (ver `data/golden/CURADORIA.md`).
- **Piloto re-julgado com o juiz novo** (50 respostas, US$ 2,09): GPT 8,6, Sabiá 7,1, Qwen 5,7, Gemma 3 5,0, Gemma 2 truncado 3,0. Com o Opus antigo eram 5,9, 6,1, 5,7, 5,9 e 4,2: o juiz que via 240 caracteres achatava as notas.
- **Ressalva.** O juiz é da OpenAI e pode favorecer o GPT mesmo sem ver o nome do modelo. Falta a amostra cega com nota humana para medir a concordância. O viés poderia trocar a ordem entre GPT e Sabiá, que já empatam, não separar o topo dos locais.
- **Arquivos e custo.** `data/avaliacao/geradores_golden_v0_ouro_k30.jsonl`, `juiz_gpt-6.3-astra_golden_v0_ouro_k30.jsonl` (US$ 9,15) e `juiz_gpt-6.3-astra_piloto_k30.jsonl`. A rodada do Opus nos 51 ouro (`juiz_geradores_golden_v0_ouro_k30.jsonl`) parou em 175 de 204 quando o crédito da Anthropic acabou e ficou só como registro.

Piloto, n = 10 (juiz antigo, Opus com 240 caracteres por acórdão):

| Gerador | Contexto | Fidelidade | Correção factual | Citação (prec. / rev.) | Latência | Nota do juiz |
|---|---|:---:|:---:|:---:|:---:|:---:|
| Sabiá 4 | 30 chunks | 0,968 | 0,404 | 0,56 / 0,65 | 4,1 s | 6,1 |
| GPT 5.2 | 30 chunks | 0,989 | 0,516 | 0,60 / 0,50 | 7,2 s | 5,9 |
| Gemma 3 12B | 30 chunks | 0,939 | 0,309 | 0,24 / 0,30 | 8,7 s | 5,9 |
| Qwen 3 14B | 30 chunks | 0,932 | 0,266 | 0,48 / 0,45 | 13,1 s | 5,7 |
| Gemma 2 9B | truncado | 0,647 | 0,311 | 0,00 / 0,00 | 7,2 s | 4,2 |

Fontes: `data/avaliacao/geradores_piloto_k30.jsonl`, `ragas_geradores_piloto_k30.jsonl`, `juiz_geradores_piloto_k30.jsonl`. A média do RAGAS exclui as abstenções.

Leituras possíveis, **a confirmar com mais pares**: fidelidade alta em todos com o contexto inteiro; a correção factual separa API de modelo local; os quatro com contexto inteiro se abstiveram nas duas premissas falsas; Qwen e Gemma 3 citaram acórdão fora do contexto.

⏳ **Falta:** repetir nos ~100 pares, com rodadas repetidas e intervalo de confiança; custo por mil consultas (API contra aquisição e energia da 4090).

### 7.3 Análise por tipo de pergunta — ⏳

Busca direta, multi-hop, evolução e fora de escopo. No piloto, o `multi_hop-004` tem revocação zero em todos os modelos, porque dois acórdãos do gabarito não vieram nos 30 chunks: um caso para discutir o limite da busca sobre o do gerador.

### 7.4 Abstenção e premissa falsa — 🟡

Taxa de abstenção correta e indevida por modelo. No piloto, todos os modelos com contexto inteiro se abstiveram nas duas premissas falsas, e o Gemma 2 truncado respondeu as duas: o contexto truncado pode **parecer** uma falha do modelo. Só vale com mais de duas premissas falsas.

## 8. Taxonomia de alucinações jurídicas — 🟡 (rascunho de 28/12)

**Já feito:** primeira classificação das 204 respostas dos 51 ouro, em `docs/TAXONOMIA_ERROS.md` (citações por código, conteúdo à mão nas 55 respostas com nota até 5). Erro dominante: atribuição indevida de tese a um acórdão. **Falta:** conferência humana de uma amostra, e rodar nos ~100 pares. Categorias iniciais do plano, anteriores a esse rascunho:

- número de acórdão inexistente;
- acórdão real citado fora do contexto recuperado;
- citação sem colegiado (a numeração reinicia por colegiado, então é ambígua);
- voto vencido tratado como decisão;
- entendimento superado apresentado como vigente (relevante na transição 8.666 → 14.133);
- afirmação sem respaldo no trecho;
- premissa falsa confirmada.

Exemplos já achados na revisão do Golden (20/12), em respostas de referência geradas por LLM: evolução de entendimento inventada entre acórdãos sem relação (18 pares); entendimento anterior à Lei 14.133 apresentado como vigente (`multi_hop-038`); efeito atribuído ao acórdão errado (`multi_hop-028`); troca de conceito, orçamento por BDI (`multi_hop-014`); pergunta que inverte o enunciado (`busca_direta-028`).

Para cada categoria: definição, exemplo, frequência por modelo e se o RAGAS ou o juiz a pegaria. A parte "o juiz pegaria?" depende da conferência manual (seção 9).

## 9. Ameaças à validade e limitações — 🟡 (já há material)

1. **Truncamento silencioso do contexto (achado de 20/12).** O prompt com 30 chunks tem ~23 mil tokens. Medido no Ollama: com `num_ctx` 16384 o Qwen avaliou 8.194 tokens, e o Gemma 2 com 8192 avaliou 4.099; só com 32768 o prompt entrou inteiro. A primeira rodada do Qwen estava truncada e mudou: citação 0,06 para 0,48, juiz 4,0 para 5,7. **Dois pontos medidos não provam a regra "metade de `num_ctx`"**; antes de afirmar, testar outros valores e registrar a versão do Ollama. A lição vale para quem compara modelos locais: conferir `tokens_entrada`.
2. **Juiz único e circular.** O Opus triou o Golden e julgou o RAGAS. A nota 0 a 10 dos geradores passou ao `gpt-6.3-astra`, da OpenAI, que avalia o GPT 5.2: risco de favorecer o próprio estilo. Falta amostra cega conferida à mão, taxa de falsa confirmação e, se houver crédito, o Opus com o juiz corrigido nos 10 do piloto como segundo juiz.
3. **O juiz antigo via 240 caracteres.** O primeiro juiz das respostas mostrava ao Opus só o começo de um chunk por acórdão e achatava as notas (todas perto de 6). Com os chunks inteiros, o GPT foi de 5,9 para 8,6 no piloto e o Gemma 3 de 5,9 para 5,0. Vale como exemplo de como o desenho do juiz muda a conclusão.
4. **Prompts do RAGAS traduzidos sem revisão humana.**
5. **Tamanho amostral.** n = 10 no piloto; sem intervalo de confiança.
6. **Uma rodada por modelo.** Os modelos locais variam com a temperatura.
7. **Recorte do corpus:** licitações e contratos, 2021 a 2026, e só as seções Voto e Acórdão na busca de produção. O recorte (`ingest/recorte.py`) aceita o acórdão que cita a 8.666 ou a 14.133 no Voto ou no Acórdão, e isso deixa entrar acórdãos de pessoal que citam essas leis de passagem (205 de aposentadoria ou pensão). Foi isso que invalidou o gabarito dos `sem_respaldo`.
8. **Limite do corpus** (caso 469/2026): a busca devolve o que o texto indexado contém.
9. **Sem validação externa:** a validação por especialistas é extensão opcional.
10. **Versões dos modelos mudam** (o Opus 4.5 sai em 22/01/2027): registrar versão e data.

## 10. Guia prático para a Administração Pública — ⏳

Recomendações que decorrem dos resultados, para quem pensa em adotar RAG em consulta de jurisprudência: o que fazer com abstenção e citação, quando um modelo local basta, o custo e a infraestrutura de uma 4090, o que a equipe tem de conferir à mão, e os riscos do contexto truncado. **Escrever só o que os dados sustentarem.**

## 11. Conclusão e trabalhos futuros — ⏳

Resumo dos achados, limitações principais e próximos passos (expansão do Golden até 250, validação por especialistas, outros ramos do direito, evolução de entendimento no tempo).

## Apêndices — ⏳

- A. Prompts: de sistema, do juiz e do RAGAS em português (`configs/prompts_ragas_pt/`).
- B. Configurações dos experimentos (`configs/*.yaml`) e commit de cada rodada.
- C. Exemplos de respostas por tipo de erro.
- D. Custos (RAGAS US$ 9,44 + 4,07; juiz Opus US$ 0,86 no piloto e US$ 2,96 nos 51 ouro, interrompido; juiz `gpt-6.3-astra` US$ 2,09 no piloto e US$ 9,15 nos 51 ouro).
- E. Como reproduzir (comandos do README).

---

## Caminho até 08/01

| Quando | O que | Depende de |
|---|---|---|
| 21–23/12 | Opus nos candidatos restantes; fila de revisão humana aberta | chave Anthropic com saldo |
| até 28/12 | Revisão humana do Golden (3 pessoas) | disponibilidade da equipe |
| 28/12–02/01 | Estágio 1 no Golden; fixar 1 ou 2 buscas | Golden fechado |
| 02–05/01 | Estágio 2 com 3 rodadas por modelo; taxonomia; amostra do juiz | estágio 1 |
| 05–07/01 | Escrever seções 1, 2, 10, 11 e resumo; figuras | resultados |
| 08/01 | Entrega do relatório e do GitHub público | — |

As datas são sugestão: o gargalo é a revisão humana do Golden, e tudo depois dele fica espremido em ~10 dias. Se o Golden não passar de ~50 pares, **declarar isso** e apresentar o estágio 2 como piloto ampliado, em vez de esticar a conclusão.
