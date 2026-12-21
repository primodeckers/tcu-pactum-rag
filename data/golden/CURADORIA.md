# Curadoria do Golden (piloto)

## Arquivos

| Arquivo | Papel |
|---|---|
| `candidatos_v0.jsonl` | 153 candidatos gerados por LLM (não publicados como Golden) |
| `piloto_juiz_opus.jsonl` | Pré-filtro automático (Claude Opus API), amostra de 20 |
| `piloto_revisao_humana.jsonl` | Decisões manter/editar/rejeitar (rascunho assistido) |
| `golden_piloto_v0.jsonl` | **Golden piloto** — só itens aceitos após curadoria assinada |
| `piloto_rejeitados.jsonl` | Itens rejeitados (auditoria) |
| `prata_juiz_opus.jsonl` | Veredicto do Opus nos 139 candidatos restantes, com `suporte_nos_30` (20/12) |
| `golden_v0.jsonl` | **Golden em dois níveis**: 51 ouro + 75 prata (após a revisão da fila e da amostra), campo `nivel` |
| `prata_revisao_humana.jsonl` | Decisões humanas na fila, na prata e na amostra (manter, editar, rejeitar) |
| `prata_fila_revisao.jsonl` | 40 pares (29 dúvidas, 11 rejeitas) para revisão humana |
| `prata_amostra_revisao.jsonl` | 20 pares da prata sorteados por tipo, para medir a taxa de erro do Opus |

## Como publicar

```powershell
# PowerShell: sem aspas (recomendado) ou aspas simples
.venv\Scripts\python.exe scripts\publicar_piloto_golden.py --revisor Alexandre Ferreira Ponte
.venv\Scripts\python.exe scripts\publicar_piloto_golden.py --revisor 'Alexandre Ferreira Ponte'

# Ou sem --revisor: o script pergunta o nome
.venv\Scripts\python.exe scripts\publicar_piloto_golden.py
```

O nome em `--revisor` é quem **assume** a curadoria (vai em `revisado_por`).
As observações registram assistência de Opus + Claude Code; a responsabilidade é humana.

## Dashboard

Painel de métricas do piloto: rota **`/dashboard`** no app Pactum (`web/`), alimentado por `web/public/metricas.json` (gerado com `scripts/gerar_metricas_dashboard.py`). Não é UI de curadoria item a item.

Fidelidade e correção factual vêm do RAGAS. Recall, citação, abstenção, latência e custo são código do projeto. Na tabela RAGAS, a primeira coluna se chama Fidelidade (fração das frases da resposta que o juiz achou no enunciado) e a segunda se chama Correção factual (também cobra o pedaço do enunciado que a resposta omitiu). A régua de cada frase é 0 ou 1: o Opus quebra a resposta em frases curtas e pergunta se dá para tirar a frase direto do enunciado. A nota do par é a fração de 1. Nos 10 pares assinados, cinco geradores têm citação, abstenção, latência e uma nota do Opus de 0 a 10 (Sabiá 6,1, GPT 5,9, Gemma 3 12B 5,9, Qwen 5,7, Gemma 2 truncado 4,2; US$ 0,86), em `data/avaliacao/juiz_geradores_piloto_k30.jsonl`. Essa nota não é a fração do RAGAS. O Golden piloto tem 10 pares, não 30. O prompt com os 30 chunks tem cerca de 23 mil tokens, e o Ollama avalia só metade de `num_ctx`. O Gemma 2 (janela de 8.192) avaliou 4.099 tokens e ficou como contexto truncado. O Qwen também foi truncado na primeira rodada (8.194 tokens com `num_ctx` 16384) e foi refeito em 20/12 com 32768, assim como o `gemma3:12b`. Sabiá, GPT, Qwen e Gemma 3 viram os 30 chunks. Nos 10 pares, fidelidade e correção: Sabiá 0,968 e 0,404, GPT 0,989 e 0,516, Gemma 3 0,939 e 0,309, Qwen 0,932 e 0,266, Gemma 2 truncado 0,647 e 0,311. RAGAS: US$ 9,44 na primeira rodada e US$ 4,07 na refeita. Arquivo `data/avaliacao/ragas_geradores_piloto_k30.jsonl`.

## Critérios do juiz

O prompt está em `scripts/piloto_juiz_golden.py`. O Opus responde só com JSON: `veredicto` (`aceita`, `rejeita` ou `duvida`), `nota` de 0 a 10 e `motivo`. Nota fora do conjunto não muda o veredicto; veredicto irreconhecível vira `duvida`.

Pré-filtro dos 20:

- pergunta clara e realista em português;
- resposta fiel aos acórdãos de suporte, sem inventar tese;
- tipo coerente (`busca_direta`, `multi_hop`, `evolucao`, `fora_de_escopo`);
- fora de escopo com abstenção ou com declaração de que não há respaldo.

A amostra é a ordem do arquivo: 7, 5, 4 e 4. O juiz não vê os chunks recuperados nessa rodada.

No rejulgamento (`scripts/rejulgar_piloto_k30.py`) os critérios de clareza, fidelidade e tipo se mantêm, e o suporte precisa aparecer entre os recuperados, ou a resposta declara ausência de respaldo. Acórdão de 2026 está dentro do corpus.

## Revalidação do juiz (15/12/2026)

Rodada nova em `piloto_juiz_revalidacao_k30.jsonl`: os 10 publicados, busca de produção (híbrida, k=30, BGE, sem expansão). O arquivo antigo `piloto_juiz_opus.jsonl` não foi sobrescrito. Nenhum par saiu ou entrou no funil: continua 153 → 20 → 14 → 10.

Quatro vereditos mudaram, todos para aceita: `busca_direta-005` (rejeita), `multi_hop-001` (rejeita), `multi_hop-003` (dúvida) e `premissa_falsa-001` (rejeita). `multi_hop-004` segue rejeita, porque 469/2026 e 470/2022 não vieram nos 30 chunks. Dúvida nesta rodada: nenhuma. A fila dos três revisores ficou vazia.

## Revisão humana (Renê, Alexandre, Elisângela)

O script `scripts/revisar_golden.py` mostra, um por vez, só o que o juiz marcou como dúvida: pergunta, resposta e candidatos recuperados. Cada um registra aprovar ou rejeitar no próprio nome. Não publica Golden.

```powershell
.venv\Scripts\python.exe scripts\revisar_golden.py --revisor Rene
.venv\Scripts\python.exe scripts\revisar_golden.py --revisor Alexandre
.venv\Scripts\python.exe scripts\revisar_golden.py --revisor Elisangela
.venv\Scripts\python.exe scripts\revisar_golden.py --resumo
```

## Golden em dois níveis (20/12/2026)

O Opus julgou os 139 candidatos que ainda não tinham passado por humano (`scripts/julgar_candidatos_prata.py`): 99 aceita, 29 dúvida, 11 rejeita, US$ 0,63. Ficaram de fora os 10 ouro e os 4 que o humano rejeitou. O `scripts/montar_golden_dois_niveis.py` monta o `golden_v0.jsonl`:

- **Ouro** (10): assinados por humano, vindos do `golden_piloto_v0.jsonl`.
- **Prata** (99): aceitos só pelo Opus. `revisado_por` vazio e aviso em `observacoes`. **Não são gabarito validado.**

**Por que o veredicto não usa a busca.** Na revalidação do piloto o suporte precisava aparecer nos 30 chunks. Para a prata isso aceitaria só o que a busca já acha e inflaria o Recall@K. Agora a posição de cada acórdão de suporte vai em `suporte_nos_30`, calculada em código.

**Composição da prata:** busca direta 49, multi-hop 17, evolução 5, fora de escopo 28. Em fora de escopo, 15 são `sem_respaldo` (a mesma resposta de abstenção fixa, sem acórdão de suporte: só testam abstenção, não entram no Recall) e 13 são premissa falsa. Evolução ficou quase toda na fila: 14 dúvidas e 7 rejeitas.

**Suporte nos 30 chunks (prata aceita com suporte, 84 pares):** todos os acórdãos em 66, ao menos um em 79. Multi-hop: todos em 8 de 17. Evolução: todos em 0 de 5.

**Como usar.** Reportar ouro e prata separados. A amostra de 20 em `prata_amostra_revisao.jsonl` serve para medir a taxa de erro da prata: no piloto, dos 14 pares que o humano revisou, 5 eram aceitos pelo Opus: o humano manteve 4, editou 1 e não rejeitou nenhum. Dos 8 que o Opus rejeitara, o humano manteve 1, editou 3 e rejeitou 4. Cinco pares aceitos é amostra pequena para estimar o erro da prata; a amostra de 20 (seção abaixo) dá a estimativa.

## Revisão humana da fila (20/12/2026)

Renê Estevam Deckers revisou os 40 da fila e os 5 de evolução da prata, comparando cada par com o enunciado de origem. Decisões em `prata_revisao_humana.jsonl`, gravadas com `scripts/registrar_revisao_prata.py`. O `montar_golden_dois_niveis.py` aplica as edições, promove a ouro os mantidos e editados e tira os rejeitados. O `golden_v0.jsonl` ficou com **32 ouro** (10 do piloto e 22 da revisão) e **94 prata**.

| Veredicto do Opus | Pares | Mantidos | Editados | Rejeitados |
|---|:---:|:---:|:---:|:---:|
| rejeita | 11 | 0 | 0 | 11 |
| dúvida | 29 | 6 | 11 | 12 |
| aceita (evolução da prata) | 5 | 2 | 3 | 0 |

- **O Opus acertou as 11 rejeições.** A dúvida dele foi informativa, mas o motivo apontado muitas vezes não era o defeito real.
- **Evolução.** O gerador junta dois acórdãos do mesmo tema com teses diferentes e inventa uma mudança ou continuidade: 18 dos 21 da fila saíram. Os 5 aceitos pelo Opus tinham a mesma tese nos dois acórdãos. Ficaram 8 pares de evolução, todos ouro.
- **Erros que a revisão corrigiu:** pergunta que inverte o enunciado (`busca_direta-028`), troca de orçamento por BDI (`multi_hop-014`), nulidade atribuída ao acórdão errado (`multi_hop-028`), resposta contraditória (`multi_hop-035`) e registro de preços para obras descrito pelo regime anterior à Lei 14.133 (`multi_hop-038`; a frase sobre o art. 85 foi acrescentada na revisão, a partir da lei).

## Revisão humana da amostra da prata (20/12/2026)

Renê Estevam Deckers revisou os 20 pares da amostra estratificada (`prata_amostra_revisao.jsonl`, semente 20261220), todos aceitos pelo Opus, contra os enunciados de origem; as datas de sessão citadas foram conferidas com a base.

| Tipo | Pares | Mantidos | Editados | Rejeitados |
|---|:---:|:---:|:---:|:---:|
| busca direta | 10 | 7 | 3 | 0 |
| multi-hop | 3 | 1 | 2 | 0 |
| evolução | 1 | 1 | 0 | 0 |
| premissa falsa | 2 | 2 | 0 | 0 |
| sem respaldo | 4 | 4 | 0 | 0 |
| **Total** | **20** | **15** | **5** | **0** |

- **Taxa de erro da prata.** Rejeição 0 de 20 (intervalo de 95%, Wilson: 0% a 16%). Edição 5 de 20 (25%; 11% a 47%). Sem os 4 `sem_respaldo`, 5 de 16 (31%).
- **Tipo de defeito.** Só um par tinha resposta errada: `busca_direta-042` invertia a exceção do Acórdão 266/2024 (o prazo de um mês vale para os casos de antecipação justificada). Os outros: pergunta que troca o fato do enunciado (`busca_direta-009`, corrigir por reenviar; `busca_direta-018`, fusão entre duas licitantes), pergunta que não pede o que a resposta traz (`multi_hop-021`) e resposta incompleta (`multi_hop-016`).
- **Leitura.** O Opus raramente aceita par inaproveitável, mas cerca de um em quatro tem defeito de formulação que só a revisão humana pegou. Os 20 viram ouro; a estimativa vale para os 75 que ficam na prata.
- **Sem respaldo (corrigido em 21/12).** Na revisão, conferimos só que o acórdão de origem dos 4 da amostra não está na base e concluímos que a abstenção estava certa. Estava errado: a base tem acórdãos de pessoal (205 de aposentadoria ou pensão e 13 de quintos ou décimos, da Primeira e da Segunda Câmara), e a busca traz acórdãos do mesmo tema. No `sem_respaldo-014`, por exemplo, o 4667/2024-Primeira Câmara admite a incorporação do décimo residual. Os 15 `sem_respaldo` vão ser revistos contra os 30 chunks que a busca traz: os sem resposta na base ficam, os com resposta viram busca direta e os ambíguos saem. Até lá ficam fora das contas de abstenção e das comparações entre geradores.
- **Busca.** Em dois pares a busca não traz o acórdão de suporte nos 30 (`busca_direta-018`, 1424/2026; `multi_hop-016`, 2378/2024). Não é defeito do par; aparece no Recall@K.

## Próximo

Gerar de novo o tipo evolução a partir de acórdãos com a mesma tese; publicar no Hugging Face com este README de método, com os níveis ouro e prata marcados.

Recall revalidado em 15/12/2026 no `golden_piloto_v0` (n=10), sem geradores. Baseline: Recall@10 = 0,60, Hit@10 = 0,70, Recall@20 = 0,85, Recall@30 = 0,95, Hit@30 = 1,00. Expansão de query: Recall@10 = 0,75, Hit@10 = 0,80; o corte 20 e o 30 pioram. Segundo passe do `BAAI/bge-reranker-v2-m3` no top 30 fundido: Recall@10 = 0,70, Hit@10 = 0,70. Produção adotada: híbrida com um passe do reranker, `k: 30` chunks, sem expansão. Confirmado: Recall@10 = 0,60, Recall@30 = 0,85, Hit@30 = 0,90. O 0,95 em trinta era numa lista de 50 chunks. No top 30 da produção, 519/2025 entra na posição 18; 2939/2021, 470/2022 e 469/2026 ficam de fora. Detalhe em `data/avaliacao/recall_piloto_v0.json` e no `/dashboard`.

RAGAS dos 153 candidatos, em 16/12/2026, em `data/avaliacao/ragas_candidatos_v0.jsonl` e no `/dashboard`, nas colunas Fidelidade e Correção factual. Gerador tratado como `qwen3:14b` (padrão de `scripts/gerar_golden.py`; o jsonl não grava o modelo). Juiz `claude-opus-4-5`. Fidelidade 0,814 e correção factual 0,738 nas 138 respostas com conteúdo. As 15 `sem_respaldo` usam a frase de abstenção e ficam com nota vazia. Contexto e referência são os enunciados de origem, não a busca de produção. Sabiá e GPT não têm candidatos nesse arquivo. Prompts em `configs/prompts_ragas_pt/`, traduzidos automaticamente e sem revisão humana.

Restrição conhecida (teste em `scripts/testar_correcao_multihop.py`, sem gravar no índice): enriquecer o texto do acórdão puxa o 2939/2021 do chunk 33 para o 1 e tira o 470/2022; reescrever a pergunta puxa o 470/2022 do chunk 38 para o 24 e tira o 2939/2021. O 469/2026 fica fora dos 50 nas duas. Os termos gerados do próprio texto foram genéricos e cada correção empurra outro gabarito para fora. Nenhuma entra em produção.
