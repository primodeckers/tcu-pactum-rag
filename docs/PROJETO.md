<p align="center">
  <img src="assets/banner.svg" alt="TCU-Pactum-RAG: benchmark aberto de RAG para a jurisprudência do TCU" width="100%">
</p>

<h1 align="center">Guia de trabalho</h1>

<p align="center">
  <img alt="Apresentação" src="https://img.shields.io/badge/apresenta%C3%A7%C3%A3o-19%2F12%2F2026-E5675F?style=for-the-badge">
  <img alt="Relatório e GitHub" src="https://img.shields.io/badge/relat%C3%B3rio%20e%20GitHub-08%2F01%2F2027-2F5496?style=for-the-badge">
  <a href="https://github.com/primodeckers/tcu-pactum-rag/actions/workflows/testes.yml"><img alt="Testes" src="https://github.com/primodeckers/tcu-pactum-rag/actions/workflows/testes.yml/badge.svg"></a>
</p>

<p align="center">
  Projeto Final da disciplina de <b>IA Generativa / LLMs</b> (Prof. Marcelo Pita).<br>
  Resume as exigências da disciplina e o que a nossa proposta nos compromete a entregar.
</p>

> [!NOTE]
> **Proposta de referência:** [Proposta_Projeto_RAG_TCU_v2.pdf](Proposta_Projeto_RAG_TCU_v2.pdf) (editável em [.docx](Proposta_Projeto_RAG_TCU_v2.docx)). A [versão original](Proposta_Projeto_RAG_TCU.pdf) fica no repositório só como histórico.

> [!IMPORTANT]
> **Estado em 15/12/2026**
> - **Fase 1** — pronta: **4.903** acórdãos no recorte, indexados com **BGE-M3** (Voto + Acórdão).
> - **Fase 2 / Golden** — **153** candidatos. Revisão humana do piloto feita: 14 pares revisados (5 mantidos, 5 editados, 4 rejeitados), 10 assinados (**ouro**). Em 20/12 o Opus julgou os 139 candidatos restantes (99 aceita, 29 dúvida, 11 rejeita; US$ 0,63) Na mesma data a fila de 40 e os 5 pares de evolução da prata passaram por revisão humana, e depois a amostra de 20 da prata; o `golden_v0.jsonl` reúne **51 ouro + 75 prata** (prata = só o juiz, sem humano). Na amostra de 20 da prata, nenhum par foi rejeitado e 5 foram editados (25%; intervalo de 95% de 11% a 47%); só um tinha resposta errada (`busca_direta-042`, exceção invertida), os outros eram de formulação. Meta de revisão humana nos ~100: **08/01/2027**.
> - **Geração** — Qwen 3 14B, Gemma 2 9B (smoke 15/12 ~58 tok/s), Sabiá 4 e GPT 5.2 testados. Sabiá/Maritaca: caminho **sem stream nativo** (API engasgava).
> - **Juiz** — Claude Opus 4.5 via **API Anthropic** (`ANTHROPIC_API_KEY` no `.env` local). Claude Max / Claude Code **não substitui** a chave de API; serve para revisão assistida.
> - **Assistente** — SSE ponta a ponta; timeout 180s; `keep_alive=30m`. `Gemma 3 27B` removido.
> - **Pipeline RAG (3 momentos)** — ingestão offline → indexação offline → consulta online.
> - **Plano** — **19/12:** demo RAG ao vivo; **08/01:** Golden ~100 + relatório. Dashboard de revisão: depois da curadoria do piloto.
> - **Pendência:** Sabiá 3 (proposta) vs `sabia-4` (código).

🟢 concluído (ou com teste). 🟡 parcial. O ponto no canto do bloco do diagrama é a mesma coisa.

## 📑 Sumário

| | Seção | | Seção |
|---|---|---|---|
| 🎯 | [1. O projeto em uma frase](#-1-o-projeto-em-uma-frase) | 💻 | [7. Código](#-7-código) |
| 📦 | [2. Entregas da disciplina](#-2-entregas-da-disciplina) | 📚 | [8. O que a literatura muda no plano](#-8-o-que-a-literatura-muda-no-nosso-plano) |
| 🔄 | [3. O que mudou na v2](#-3-o-que-mudou-da-proposta-original-para-a-v2) | 📅 | [9. Calendário sugerido](#-9-calendário-sugerido) |
| 🎁 | [4. O que a proposta promete](#-4-o-que-a-proposta-promete-entregar) | 👥 | [10. Equipe e papéis](#-10-equipe-e-papéis) |
| 🔌 | [5. Infraestrutura](#-5-infraestrutura) | 🚨 | [11. Riscos e como lidar](#-11-riscos-e-como-lidar) |
| 📋 | [6. Plano de trabalho](#-6-plano-de-trabalho) | 🧭 | [12. Decisões em aberto](#-12-decisões-em-aberto) |

---

## 🎯 1. O projeto em uma frase

> [!IMPORTANT]
> Construir um **benchmark aberto em português** com acórdãos do TCU sobre licitações e contratos e usá-lo para **comparar arquiteturas de RAG** — modelos abertos rodando em uma única GPU local contra modelos proprietários via API — medindo precisão jurídica, alucinação e custo. O mesmo pipeline vira um **assistente de consulta** demonstrável.

<p align="center">
  <img src="assets/pipeline.svg" alt="Pipeline: dados abertos do TCU, ingestão, chunking, cabeçalho contextual e índices Qdrant e BM25; na consulta, pergunta, filtros, busca híbrida, reranking, geração, resposta e avaliação contra o Golden Dataset" width="100%">
</p>

---

## 📦 2. Entregas da disciplina

| Etapa | Entrega | Pontos | Data limite | Situação |
|:---:|---|:---:|---|---|
| 1 | Definição das equipes (3–4 pessoas) | 0 | 15/11/2026 | ✅ Concluída |
| 2 | Proposta de projeto (PDF ou Word) | 1,0 | **21/11/2026, 23:59** | 📝 v2 pronta; enviar na plataforma |
| 3 | Apresentação do projeto/sistema | 3,0 | **19/12/2026** | ⏳ A fazer |
| 4 | Relatório de projeto (ensaio ou artigo) | 4,0 | **08/01/2027** | ⏳ A fazer |
| 5 | Códigos e arquivos em GitHub público | 2,0 | **08/01/2027** | 🟢 Pipeline + assistente + índice real; falta experimentos completos e publicação |

### Pendências da Etapa 2

- [ ] **Divisão de papéis** — confirmar com o grupo a seção 2 da proposta.
- [ ] **Envio da v2** — subir o PDF na plataforma (tentativas ilimitadas, dá para reenviar).

---

## 🔄 3. O que mudou da proposta original para a v2

| Tema | Original | v2 |
|---|---|---|
| 👥 Equipe | Marcadores sem nome, 4 papéis | 3 integrantes nomeados, papéis redistribuídos |
| 💬 Sistema | Só benchmark e pipeline | Inclui assistente de consulta demonstrável |
| 📚 Golden Dataset | 150 a 250 pares | Mínimo de 100, com expansão até 250 |
| ✂️ Recorte | Acórdãos "regidos pela Lei 14.133" | Licitações e contratos de 2021 a 2026, cobrindo a transição da Lei 8.666 para a 14.133 |
| 🖥️ Hardware | "Hardware da equipe", sem definição | RTX 4090 de 24 GB, com seção própria de infraestrutura |
| 🏠 Modelos locais | 7B a 14B | 7B a 14B, mais um de 27B a 32B como teto |
| 👩‍⚖️ Juiz | Sem definição de onde roda | Via API |
| 🧪 Experimentos | Matriz completa | Dois estágios: recuperação primeiro, geração depois |
| 🎓 Especialistas | Parte do escopo | Extensão opcional; a equipe revisa os pares (meta; ver nível ouro e prata na Fase 2) |

---

## 🎁 4. O que a proposta promete entregar

| | Entrega | Descrição |
|:---:|---|---|
| 💬 | **Assistente de consulta** | Pergunta em linguagem natural, resposta com os acórdãos citados; apresentado em funcionamento em 19/12 |
| 📚 | **Benchmark TCU-Pactum-RAG** | No mínimo 100 pares pergunta–resposta revisados pela equipe (meta de até 250), com acórdãos de referência, publicado no Hugging Face |
| 🔧 | **Pipeline reprodutível** | Código aberto de ingestão, indexação, recuperação, geração e avaliação |
| 📊 | **Comparativo empírico** | Qualidade, latência e custo das configurações, confrontando APIs com modelos abertos em uma RTX 4090 |
| 🧭 | **Taxonomia de alucinações jurídicas** | Catálogo dos tipos de erro observados |
| 📘 | **Guia prático** | Recomendações para adoção segura de RAG na Administração Pública |

A taxonomia e o guia podem ser seções do relatório, sem virar documentos separados.

---

## 🔌 5. Infraestrutura

<p align="center">
  <img src="assets/infra.svg" alt="A RTX 4090 do Renê roda embeddings, reranking e LLMs abertos; as APIs rodam os modelos proprietários, o Sabiá e o LLM-juiz" width="100%">
</p>

**Regras de trabalho que decorrem disso:**

- **Tudo por script** — cada experimento recebe um arquivo de configuração, roda do começo ao fim sem supervisão e salva resultados parciais e finais.
- **Desenvolver com amostra** — cada etapa é testada com algumas dezenas de acórdãos e perguntas, na própria máquina ou via API; a versão completa roda na GPU depois de subir para o GitHub.
- **Resultados no repositório** — os resultados voltam para o Git junto com a configuração usada.
- **Janela de contexto explícita** — definir `num_ctx` no Ollama, igual para todos os modelos locais; o padrão é pequeno e trunca o contexto recuperado sem avisar. **Medido em 20/12:** o Ollama avalia só metade de `num_ctx` quando o prompt não cabe, e o prompt com 30 chunks tem cerca de 23 mil tokens. Para K = 30, `num_ctx` precisa ser 32768 e o `tokens_entrada` gravado na geração tem de ficar entre 17 e 24 mil. Se ficar em 4.099 ou 8.194, o modelo foi truncado.
- **Teste-piloto primeiro** — cerca de 20 perguntas antes das rodadas completas, para medir o tempo por modelo.

> [!WARNING]
> **Plano B:** RTX 4090 alugada (RunPod ou Vast.ai), na faixa de US$ 0,30 a 0,90 por hora em novembro de 2026.

---

## 📋 6. Plano de trabalho

| Fase | Foco | Estado do código |
|---|---|---|
| [🧹 Fase 1](#-fase-1--coleta-e-corpus) | Coleta e corpus | 🟢 **4.903** acórdãos indexados (BGE-M3) |
| [📚 Fase 2](#-fase-2--golden-dataset) | Golden Dataset | 🟡 153 candidatos; piloto Opus 20 feito; revisão humana a seguir |
| [🔧 Fase 3](#-fase-3--pipeline-rag-e-assistente) | Pipeline RAG e assistente | 🟢 recuperação + clientes LLM + UI React |
| [🧪 Fase 4](#-fase-4--experimentos-em-dois-estágios) | Experimentos em dois estágios | 🟡 métricas prontas; executor / rodadas a fazer |
| [🚀 Fase 5](#-fase-5--entregas-finais) | Entregas finais | ⏳ apresentação 19/12 |

### 🧹 Fase 1 — Coleta e corpus

**Situação:** ✅ corpus e índice prontos para a demo (14/12/2026).

- [x] **Download dos CSVs** — Portal de Dados Abertos do TCU, seção Jurisprudência: acórdãos de inteiro teor, Jurisprudência Selecionada, súmulas e respostas a consultas.
- [x] **Leis de referência** — texto das Leis nº 14.133/2021 e nº 8.666/1993 (filtros de regime no assistente).
- [x] **Recorte** — licitações e contratos, 2021–2026, decisões de mérito do Plenário e das Câmaras → **4.903** acórdãos.
- [x] **Regime legal** 🟢
  - Marca cada acórdão com o regime que aplica: 8.666, 14.133 ou ambos.
  - A marcação usa menção explícita no Voto e no Acórdão, não no Relatório.
  - [ ] Conferir uma amostra à mão (qualidade).
- [x] **Limpeza e metadados** 🟢
  - Preserva número/ano, colegiado, relator, data da sessão, tipo de processo e assunto.
  - O CSV de acórdãos já traz Relatório, Voto, Acórdão e Declaração de voto em colunas próprias, em HTML: não é preciso cortar o texto em seções, só converter o HTML em parágrafos.
  - Descarta acórdãos sigilosos e invalidados (coluna `SITUACAO`) e Acórdãos de Relação, que não têm relatório nem voto.
  - A coluna `MINISTROAUTORVOTOVENCEDOR` ajuda a identificar casos com voto vencido.
- [x] **Volumes reais** — confirmados em parte:

  | Componente | Estimativa | Confirmado |
  |---|---|---|
  | Acórdãos do recorte | 3.000 a 5.000 | **4.903** (índice BGE-M3) |
  | Enunciados da Jurisprudência Selecionada | 1.000 a 2.000 | usados na geração Golden |
  | Texto total | 40 a 80 milhões de tokens | a medir no relatório |
  | Chunks indexados | 100 mil a 300 mil | em `data/indices/` (gitignore) |
- [ ] **Versionamento** — versionar o corpus limpo (política: raw/processed/indices fora do Git).

### 📚 Fase 2 — Golden Dataset

<p align="center">
  <img src="assets/golden.svg" alt="Composição do Golden Dataset: busca direta 35%, multi-hop 25%, evolução 20%, fora de escopo 20%" width="100%">
</p>

| | Tipo | O que testa | Participação |
|:---:|---|---|:---:|
| 🎯 | Busca direta | Enunciado em um único acórdão | ≈ 35% |
| 🔗 | Síntese multi-hop | Cruzamento de dois ou mais acórdãos | ≈ 25% |
| 🕰️ | Evolução jurisprudencial | Mudança de entendimento, inclusive na transição da 8.666 para a 14.133 | ≈ 20% |
| 🚫 | Fora de escopo | Pergunta sem respaldo; mede abstenção | ≈ 20% |

> [!TIP]
> Dentro de "fora de escopo", incluir perguntas com **premissa falsa** — por exemplo, "qual acórdão autorizou X?" quando o TCU decidiu o contrário. Na literatura recente, é o tipo de pergunta que mais provoca alucinação ([seção 8](#-8-o-que-a-literatura-muda-no-nosso-plano)).

- [x] **Geração das perguntas** — a partir dos enunciados da Jurisprudência Selecionada (`scripts/gerar_golden.py`); **153** candidatos em `data/golden/candidatos_v0.jsonl`.
- [ ] **Mínimo de 100 pares revisados por humano** — meta **08/01/2027**; fluxo híbrido (Opus API + revisão humana). **Situação em 20/12:** 126 pares em `data/golden/golden_v0.jsonl`; 51 têm revisão humana (ouro) e 75 só a triagem do Opus (prata). A meta só se cumpre com a revisão humana da fila e da prata.
- [x] **Piloto juiz Opus (15/12)** — `scripts/piloto_juiz_golden.py` → `data/golden/piloto_juiz_opus.jsonl` (20 pares estratificados; 11/8/1; ~US$ 0,07).

**Critérios do juiz.** O Opus recebe um prompt fixo e devolve só este JSON: `veredicto` (`aceita`, `rejeita` ou `duvida`), `nota` de 0 a 10 e `motivo` em uma frase. O script não transforma a nota em veredicto. Veredicto fora dessas três palavras vira `duvida`. Saída com teto de 256 tokens.

No pré-filtro dos 20 (`scripts/piloto_juiz_golden.py`), os critérios são:

- pergunta clara e realista em português;
- resposta fiel aos acórdãos de suporte indicados, sem inventar tese;
- tipo coerente com `busca_direta`, `multi_hop`, `evolucao` ou `fora_de_escopo`;
- `fora_de_escopo` com resposta de abstenção ou com indicação de que não há respaldo.

A amostra não é aleatória. O script pega, na ordem do arquivo, 7 buscas diretas, 5 multi-hop, 4 evoluções e 4 fora de escopo. O juiz vê a pergunta, a resposta de referência, os acórdãos de suporte e o enunciado de origem. Não vê a lista recuperada.

No rejulgamento dos 10 publicados (`scripts/rejulgar_piloto_k30.py`), os dois primeiros critérios se repetem e entra um terceiro: o acórdão de suporte precisa aparecer entre os recuperados, ou a resposta declara ausência de respaldo. O prompt também fixa que o corpus vai de 2021 a 2026, para um acórdão de 2026 não ser tratado como data futura. Essa rodada gravou `data/golden/piloto_juiz_revalidacao_k30.jsonl` e não alterou o arquivo do pré-filtro.
- [x] **Revisão humana do piloto** — Alexandre Ferreira Ponte revisou 14 pares: 5 mantidos, 5 editados, 4 rejeitados. Os 10 aceitos estão em `golden_piloto_v0.jsonl`. Cruzando com o Opus: dos 5 que ele aceitara, o humano manteve 4 e editou 1; dos 8 que ele rejeitara, manteve 1, editou 3 e rejeitou 4. Amostra pequena demais para estimar o erro da prata.
- [x] **Juiz Opus nos demais candidatos (20/12)** — `scripts/julgar_candidatos_prata.py` → `data/golden/prata_juiz_opus.jsonl`. Foram 139 candidatos (os 153 menos os 10 ouro e os 4 rejeitados pelo humano): **99 aceita, 29 dúvida, 11 rejeita**, US$ 0,63. O prompt é o do piloto (pergunta, resposta, acórdãos de suporte e enunciado de origem), com a instrução de usar `duvida` na dúvida.
  - **O veredicto não depende da busca.** Exigir que o suporte apareça nos 30 chunks, como no rejulgamento, aceitaria só o que a busca já acha e inflaria o Recall@K. A posição de cada acórdão de suporte nos 30 chunks é calculada em código e gravada em `suporte_nos_30`.
  - **Suporte nos 30 chunks (prata aceita, 84 pares com suporte):** todos os acórdãos em 66, ao menos um em 79. Multi-hop: todos em 8 de 17. Evolução: todos em 0 de 5.
- [x] **Golden em dois níveis (20/12)** — `scripts/montar_golden_dois_niveis.py`. O schema `ItemGolden` ganhou o campo `nivel` (`ouro` ou `prata`).
  - `data/golden/golden_v0.jsonl`: montado com 109 pares, **10 ouro** (assinados) e **99 prata**; depois da revisão da fila, 126 pares, **32 ouro** e **94 prata**; depois da amostra, **51 ouro** e **75 prata** (só o Opus; `revisado_por` vazio e aviso em `observacoes`).
  - `prata_fila_revisao.jsonl`: 40 pares (29 dúvidas e 11 rejeitas) para o humano decidir; 21 são de evolução.
  - `prata_amostra_revisao.jsonl`: 20 pares da prata, sorteados por tipo com semente fixa (20261220), para medir a taxa de erro do Opus.
  - **Composição da prata:** busca direta 49, multi-hop 17, evolução 5, fora de escopo 28. Em fora de escopo, **15 são `sem_respaldo`**: a mesma resposta de abstenção fixa e nenhum acórdão de suporte, então só testam abstenção e não entram no Recall. Os outros 13 são premissa falsa. **Correção de 21/12:** o acórdão de origem desses pares não está na base, mas outros do mesmo tema estão (a base tem 205 acórdãos de aposentadoria ou pensão e 13 de quintos ou décimos), e a busca os traz. Em parte dos pares a pergunta tem resposta, e a abstenção como gabarito está errada. Os 15 vão ser revistos; até lá ficam fora das contas de abstenção.
  - **Cuidado:** a prata não é gabarito validado. Reportar ouro e prata separados e não tirar conclusão só da prata, porque o Opus também é o juiz das métricas de geração.
- [x] **Registro de cada item** 🟢
  - Campos: pergunta, resposta de referência, acórdãos de suporte, tipo de pergunta.
  - Esquema `ItemGolden` em `src/tcu_pactum/schema.py`.
- [x] **Revisão humana da fila (20/12)** — Renê Estevam Deckers revisou os 40 da fila e os 5 de evolução da prata (`data/golden/prata_revisao_humana.jsonl`, via `scripts/registrar_revisao_prata.py`): 8 mantidos, 14 editados, 23 rejeitados. O `montar_golden_dois_niveis.py` promove a ouro os mantidos e editados, com as edições, e tira os rejeitados; a amostra de 20 fica congelada.
  - **O Opus acertou as 11 rejeições.** Das 29 dúvidas, 6 foram mantidas, 11 editadas e 12 rejeitadas; o motivo que ele apontava muitas vezes não era o defeito real.
  - **O gerador de evolução junta acórdãos sem relação** do mesmo tema da Jurisprudência Selecionada e inventa uma mudança ou continuidade: 18 dos 21 de evolução da fila saíram. Os 5 que o Opus aceitou eram bons (3 editados para corrigir exageros). Evolução tem 8 pares, todos ouro.
  - **Erros corrigidos na revisão:** pergunta que inverte o enunciado (`busca_direta-028`), troca de conceito, orçamento por BDI (`multi_hop-014`), nulidade atribuída ao acórdão errado (`multi_hop-028`), resposta contraditória (`multi_hop-035`) e entendimento anterior à 14.133 apresentado como vigente (`multi_hop-038`).
- [x] **Revisão da amostra de 20 da prata (20/12)** — 15 mantidos, 5 editados, 0 rejeitados. Editados: perguntas mal formuladas (`busca_direta-009`, `busca_direta-018`), pergunta que não pedia o que a resposta trazia (`multi_hop-021`), resposta incompleta (`multi_hop-016`) e exceção invertida (`busca_direta-042`). Os 20 viram ouro; a estimativa vale para os 75 que ficam na prata.
- [ ] **Gerar de novo o tipo evolução** — partir de pares de acórdãos que tratem da mesma tese; os 8 que ficaram mostram o formato.
- [ ] **Plus, se houver tempo e gente** — validar uma amostra com 2–3 especialistas e calcular a concordância (kappa de Cohen ou Fleiss).
- [ ] **Expansão** — até 250 pares, se houver tempo.

### 🔧 Fase 3 — Pipeline RAG e assistente

Cada etapa precisa ser intercambiável por configuração.

- [ ] **Chunking** 🟢 código pronto
  - Três estratégias: tamanho fixo com sobreposição, estrutural (seção e parágrafo numerado) e semântico.
  - Todo chunk carrega número do acórdão, colegiado, data, relator, seção e regime legal.
  - Um **cabeçalho contextual** com esses dados ("Acórdão 1234/2023-Plenário | Sessão de … | Seção: Voto") é prefixado ao texto antes de embedar e de indexar no BM25.
- [ ] **Indexação** 🟢 código pronto
  - Embeddings densos: BGE-M3, multilingual-E5-large e, como candidato novo, Qwen3-Embedding.
  - Base vetorial no Qdrant e índice lexical BM25.
- [ ] **Recuperação** 🟢 código pronto — três variantes:
  - vetorial pura (semântica);
  - híbrida BM25 + densa, com Reciprocal Rank Fusion;
  - híbrida com reranking por cross-encoder (bge-reranker-v2-m3), sobre 50 candidatos.
- [ ] **Filtros por metadados** 🟢 código pronto
  - Uma camada combinável com qualquer das três variantes, e não uma variante isolada: assim o experimento mede o ganho do filtro separadamente.
  - Aplicados **antes** do ranqueamento.
  - Campos: data da sessão, colegiado, seção (Relatório, Voto, Acórdão) e regime legal.
  - Filtro fixo por configuração, por exemplo só Voto e Acórdão: o Relatório traz alegações das partes e da unidade técnica, e não o entendimento do Tribunal.
  - Filtro extraído da pergunta por regras ("Plenário", "a partir de 2022", "Lei 14.133"). Pergunta que cita as duas leis não recebe filtro de regime, porque é de transição.
  - No assistente, os mesmos filtros aparecem como campos da interface.

<p align="center">
  <img src="assets/filtros.svg" alt="Filtros por metadados: a pergunta passa por extração por regras, é combinada com os filtros fixos da configuração e os filtros resultantes são aplicados no BM25 e no Qdrant antes do ranqueamento; filtrar depois esvazia o top-K" width="100%">
</p>

- [x] **Geração** 🟢 prompt + clientes em `generation/cliente.py`
  - Citação obrigatória do número do acórdão, uso exclusivo do contexto recuperado e abstenção explícita quando não houver respaldo.
  - Separar alegação e voto vencido de decisão.
  - Ordenar entendimentos divergentes por data e apontar premissa falsa.
- [x] **Modelos geradores** — versões em `configs/exemplo_estagio2.yaml` e no seletor da UI:

  | Categoria | Modelo | Tag | Onde roda | Situação |
  |---|---|---|---|---|
  | 🏠 Aberto | Qwen 3 14B | `qwen3:14b` (`num_ctx=32768` nos experimentos) | Ollama / 4090 | ✅ geração + streaming |
  | 🏠 Leve | Gemma 3 12B | `gemma3:12b` (`num_ctx=32768`) | Ollama / 4090 | ✅ 10 pares com os 30 chunks (20/12) |
  | 🏠 Leve (descartado nos experimentos) | Gemma 2 9B | `gemma2:9b` (`num_ctx=8192`) | Ollama / 4090 | smoke 15/12; janela de 8k não comporta os 30 chunks, fica só no assistente (K = 10) |
  | ☁️ PT-BR | Sabiá 4 | `sabia-4` | Maritaca | ✅ geração testada |
  | ☁️ Proprietário | GPT 5.2 | `gpt-5.2` | OpenAI | ✅ geração testada |
  | 🧬 Embeddings | BGE-M3 (ativo); E5 / Qwen3-Embedding candidatos | — | 4090 | índice atual = BGE |
  | 🥇 Reranker | bge-reranker-v2-m3 | — | 4090 | no pipeline |
  | 👩‍⚖️ Juiz | Claude Opus 4.5 | `claude-opus-4-5` | Anthropic API | ✅ chave local; piloto 20 OK |

  > `Gemma 3 27B` saiu do seletor/Ollama (VRAM). Opus **não** é gerador na UI — só juiz no YAML/scripts.
  > Pendência: proposta/plano falam em **Sabiá 3**; código usa **`sabia-4`**. Registrar e alinhar depois.
- [x] **Assistente de consulta** — React (`web/`) + FastAPI (`assistente/`). Seletor de modelo, filtros de lei/colegiado/período, markdown na resposta.
  - **Streaming SSE** ponta a ponta: `cliente.py` (`gerar_stream` Ollama NDJSON + Chat Completions), `servico.responder_stream`, `/api/perguntar` em `text/event-stream`, `web/src/api.ts` com `ReadableStream`, `App.tsx` renderiza deltas e atualiza o rodapé (tokens/tempos) ao vivo.
  - **Sincronização:** evento `trechos` só sai junto com o primeiro `delta` (gap zero na UI).
  - **Resiliência:** timeout de consulta **180s** (`AbortController`); spinner desliga em erro/timeout; Ollama com `keep_alive=30m`.

### 🧪 Fase 4 — Experimentos em dois estágios

<p align="center">
  <img src="assets/estagios.svg" alt="Experimentos em dois estágios: teste-piloto, estágio 1 combina chunking, embedding e busca e mede Recall@K, Hit@K e MRR; as 1 ou 2 melhores configurações seguem para o estágio 2, que compara geradores abertos e proprietários; depois, análise por tipo de pergunta" width="100%">
</p>

- [ ] **Teste-piloto** — na GPU, com cerca de 20 perguntas, para medir tempos.
- [ ] **Estágio 1 · recuperação** — rodar todas as combinações de chunking, embeddings e recuperação e medir só Recall@K, Hit@K e MRR, sem gerar respostas.
  - **Piloto medido em 15/12/2026** no índice `estagio1-estrutural-hibrida-rerank`, Golden `golden_piloto_v0` (n=10). Métrica por acórdão, a partir de 50 chunks. O reranker `bge-reranker-v2-m3` já estava no pipeline; não foi trocado. O Golden não foi escalado e nenhum gerador rodou.
  - **Baseline — Recall@10 = 0,60.** A pergunta inteira, busca híbrida e um passe do reranker, lista de 50 chunks, corte por acórdão. MRR 0,45. Recall@1/5/10/20/30 = 0,25 / 0,45 / 0,60 / 0,85 / 0,95. Hit@1/5/10/20/30 = 0,30 / 0,60 / 0,70 / 0,90 / 1,00. Hit@10 = 0,70. O 0,60 no top dez sai daí: em vários multi-hop só um dos dois acórdãos do gabarito cabe nas dez primeiras posições. O 0,95 em trinta conta acórdãos únicos nessa lista de 50 chunks. Repete a rodada anterior.
    - **Por quê.** A pergunta multi-hop junta duas teses numa frase só. A busca ranqueia o trecho que casa com a frase inteira e deixa o segundo acórdão mais abaixo. Por isso o Recall sobe bastante de 10 (0,60) para 20 (0,85) e chega a 0,95 em 30.
  - **Expansão — Recall@10 = 0,75.** A pergunta coordenada vira partes (`e quais/como/…`) e o `gemma2:9b` escreve uma linha de busca. Cada lista passa pelo rerank e as listas se fundem por RRF. MRR 0,48. Recall@1/5/10/20/30 = 0,25 / 0,55 / 0,75 / 0,80 / 0,85. Hit@1/5/10/20/30 = 0,30 / 0,70 / 0,80 / 0,80 / 0,90. Não entrou no assistente.
    - **Por quê a expansão ajudou o top dez.** Cada parte da pergunta busca o seu acórdão. A fusão sobe o que várias buscas concordam em colocar perto do topo, e o Recall@10 passa de 0,60 para 0,75. Hit@10 passa de 0,70 para 0,80.
    - **Por quê o corte 20 e o 30 pioram.** A mesma fusão reordena a lista. Acórdãos que a pergunta inteira já trazia por volta da posição 18–29 descem ou saem. Recall@20 cai de 0,85 para 0,80 e Recall@30 cai de 0,95 para 0,85. O ganho no topo custa alcance mais longe.
  - **Segundo passe do reranker — Recall@10 = 0,70.** O `BAAI/bge-reranker-v2-m3` pontua de novo os 30 chunks do topo fundido, contra a pergunta original. MRR 0,45. Recall@1/5/10/20/30 = 0,25 / 0,45 / 0,70 / 0,80 / 0,85. Hit@1/5/10/20/30 = 0,30 / 0,60 / 0,70 / 0,80 / 0,90. Não entrou no assistente.
    - **Por quê o re-ranking piorou.** O segundo passe só enxerga os 30 chunks que a expansão deixou no pool e os compara com a frase inteira. O que a expansão tinha empurrado para fora desse pool (519/2025, 2939/2021, 469/2026) não é reavaliado. O 470/2022 estava no pool e ficou na posição 22. A frase inteira favorece de novo o trecho que casa com as duas teses ao mesmo tempo, e o Recall@10 volta de 0,75 para 0,70 — acima da baseline (0,60), abaixo da expansão.
  - **Posição dos multi-hop fora do top dez.** Nas três listas de 50 chunks, baseline / expansão / segundo passe: 519/2025-Plenário 18 / fora / fora; 2939/2021-Plenário 25 / 35 / fora dos 30; 470/2022-Plenário 29 / 22 / 22; 469/2026-Plenário fora dos 50 nas três.
  - **Produção — Recall@30 = 0,85.** `hibrida_rerank`, um passe do `BAAI/bge-reranker-v2-m3`, `k: 30` chunks, sem expansão e sem segundo passe (`configs/exemplo_estagio1.yaml`). Confirmado na rota que a consulta devolve (30 chunks, cerca de 22 acórdãos únicos): MRR 0,45. Recall@1/5/10/20/30 = 0,25 / 0,45 / 0,60 / 0,85 / 0,85. Hit@1/5/10/20/30 = 0,30 / 0,60 / 0,70 / 0,90 / 0,90. Artefato: `data/avaliacao/recall_piloto_v0.json`.
    - **Por quê 0,85 e não 0,95.** O 0,95 pedia o corte de 30 acórdãos numa lista de 50 chunks. A consulta devolve 30 chunks, que viram cerca de 22 acórdãos. O Recall@30 dessa lista é o recall do conjunto inteiro: 0,85. Hit@30 cai de 1,00 para 0,90 porque o `multi_hop-004` fica com os dois acórdãos fora desses 30 chunks. No que a consulta devolve, 519/2025-Plenário entra na posição 18; 2939/2021, 470/2022 e 469/2026 ficam de fora.
  - **Rejulgamento com essa busca — 4 vereditos mudaram para aceita.** O Opus viu de novo os 10 pares publicados, agora com os acórdãos que a produção recupera (`scripts/rejulgar_piloto_k30.py`, `data/golden/piloto_juiz_revalidacao_k30.jsonl`). O arquivo antigo não foi sobrescrito. O funil continua 153 → 20 → 14 → 10.
    - **Por quê mudaram.** A rodada anterior julgava o par sem a lista recuperada. Nesta, o juiz só aceita quando o acórdão de suporte aparece entre os 30 chunks. `busca_direta-005` foi de rejeita para aceita: o 318/2026-Plenário veio em 1º e confirma o parcelamento. `multi_hop-001` foi de rejeita para aceita: 894/2021 na posição 3 e 2613/2026 na 12. `multi_hop-003` foi de dúvida para aceita: 1002/2026 em 1º e 878/2026 na 6. `premissa_falsa-001` foi de rejeita para aceita: o 4668/2026-Segunda Câmara na posição 6 confirma que o TCU tratou a prática como irregular, e a resposta refuta a premissa.
    - **`multi_hop-004` continua rejeita.** 469/2026-Plenário e 470/2022-Plenário não vieram nos 30 chunks. Sem os dois no contexto, o juiz não valida a resposta de referência.
  - **Golden v0 — Recall@30 = 0,83 nos ouro (49 pares, recalculado em 29/12; as linhas sem reranker e com 50 chunks seguem nos 47 pares de 20/12).** `scripts/avaliar_recall_golden.py --nivel ouro|prata`, mesma rota de produção (híbrida, reranker, 30 chunks), medida no acórdão. Pares sem acórdão de suporte (`sem_respaldo`) ficam de fora. Artefatos: `data/avaliacao/recall_golden_v0_ouro.json` e `recall_golden_v0_prata.json`.

    | Nível | Pares com gabarito | Recall@1 | Recall@5 | Recall@10 | Recall@30 | Hit@30 | MRR |
    |---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
    | Ouro, produção | 49 | 0,37 | 0,64 | 0,74 | 0,83 | 0,94 | 0,66 |
    | Ouro, sem reranker | 47 | 0,31 | 0,59 | 0,73 | 0,81 | 0,94 | 0,59 |
    | Ouro, reranker e 50 chunks | 47 | 0,35 | 0,63 | 0,73 | 0,86 | 0,98 | 0,64 |
    | Prata, produção | 64 | 0,45 | 0,73 | 0,81 | 0,88 | 0,94 | 0,61 |
    | Prata, sem reranker | 64 | 0,27 | 0,53 | 0,70 | 0,86 | 0,91 | 0,45 |

    - **Por tipo, nos ouro (produção).** Busca direta (18): Recall@30 0,94. Multi-hop (19): Recall@10 0,66, Recall@30 0,82, Hit@30 0,95. Premissa falsa (4): 1,00. **Evolução (8): Recall@30 0,50**, Hit@30 0,88. Na prata: busca direta (39) 0,92, multi-hop (14) 0,68, premissa falsa (11) 1,00.
    - **Por quê evolução fica em 0,50.** Em 7 dos 8 pares o acórdão antigo, da 8.666, fica fora dos 30 chunks; em 6 desses o recente vem entre os 3 primeiros (no `evolucao-029` os dois ficam fora). Em 6 deles a pergunta cita só a Lei 14.133 e o filtro de regime extraído da pergunta (`retrieval/filtros_consulta.py`) aceita só acórdãos da 14.133 ou dos dois regimes; o antigo sai antes da busca. Tirar o filtro não basta: rodando sem ele, nenhum desses acórdãos antigos entra nos 30, porque a pergunta usa o vocabulário da lei nova. Correção a testar: não filtrar regime quando a pergunta indica transição (“com a entrada em vigor”, “evoluiu”, “após a vigência”) e fazer uma segunda busca dirigida ao regime anterior.
    - **O reranker** quase não muda o Recall@30 (0,81 → 0,82 nos ouro), mas sobe o topo: MRR 0,59 → 0,64 nos ouro e 0,45 → 0,61 na prata.
    - **30 chunks são em média 20 acórdãos distintos** (mínimo 6). Por isso Recall@20 e Recall@30 da produção são iguais; 50 chunks levam o Recall@30 a 0,86 e o Hit@30 a 0,98 nos ouro.
    - **Comparação com o piloto (10 pares):** Recall@10 0,60 → 0,73; Recall@30 0,85 → 0,82.
  - **Cronograma.** O Golden de 100 pares não entra na demo de 19/12. A conta e o que fica para 08/01 estão em `docs/LIMITACOES_CRONOGRAMA.md`.
  - **Limitações conhecidas.**
    - **Caso de borda — 469/2026-Plenário.** A pergunta do `multi_hop-004` pede certidão de acervo técnico (CAT) do Crea para empresa. O acórdão está no índice (12 chunks, Voto e Acórdão). O texto fala do art. 67 da Lei 14.133 e de inscrição no conselho. As expressões “certidão de acervo técnico”, “certidão de acervo” e “Crea” não aparecem nesse texto. A resposta de referência usa o 469 para o ponto de que a lei só exige inscrição regular. Esse elo não está escrito com as palavras da pergunta. A limitação é do corpus: a busca devolve o que o texto indexado contém. O pipeline ranqueou os trechos que existem.
    - **Teste das duas correções, fora da produção** (`scripts/testar_correcao_multihop.py`, lista de 50 chunks, corte da consulta = chunk 30). Enriquecer a cópia em memória com termos tirados do próprio acórdão: 2939/2021 vai do chunk 33 para o 1, e o 470/2022 sai da lista. Reescrever a pergunta na hora da busca: 470/2022 vai do chunk 38 para o 24, e o 2939/2021 sai, junto com o 519/2025. O 469 continua fora dos 50 nas duas.
    - **Por quê cada correção salva um e perde o outro.** As duas puxam o ranking para vocabulários diferentes. Enriquecer o índice aumenta o peso do texto que o 2939 já tem (a tese do contrato social) e esse acórdão sobe; o mesmo ruído — os termos gerados foram genéricos, como “medida cautelar” e “concorrência pública” — derruba o 470, que estava no limite da lista. Reescrever a pergunta encurta a busca para certidão de acervo e Crea, vocabulário que o 470 contém uma vez, e ele entra no top 30; a cláusula do 2939 deixa de ser buscada e ele sai. Termos copiados do próprio 469 não criam “Crea” nem “certidão de acervo”, e reescrever a pergunta sobre CAT não inventa “art. 67”. Nenhuma das duas entra na rota de produção: cada uma também empurra gabaritos que já estavam no top 30.
- [ ] **Estágio 2 · geração** — fixar as uma ou duas melhores configurações de recuperação e comparar os modelos geradores.

**Piloto nos 10 (16/12/2026, refeito em 20/12/2026).** O arquivo `golden_piloto_v0` tem 10 pares, não 30. Qwen 3 14B, Gemma 3 12B, Sabiá 4 e GPT 5.2 responderam esses 10 com a busca de produção (K = 30, um passe do BGE, sem expansão) e viram os 30 chunks inteiros: 17 a 24 mil tokens de entrada por resposta, conferidos no `tokens_entrada` gravado. O Gemma 2 9B ficou na série como contexto truncado. Respostas em `data/avaliacao/geradores_piloto_k30.jsonl`; notas RAGAS em `data/avaliacao/ragas_geradores_piloto_k30.jsonl`.

**Correção de 20/12 · a janela do Ollama.** A primeira rodada do Qwen usou `num_ctx` 16384 e ele também foi truncado, não só o Gemma. Medido no Ollama: com 16384 o Qwen avaliou 8.194 tokens, e o Gemma 2 com 8192 avaliou 4.099, metade da janela em cada caso. O prompt completo tem 23.203 tokens. Os docs diziam que só o Gemma estava truncado. O Qwen foi refeito com `num_ctx` 32768 e agora vê o prompt inteiro. A série antiga dele (fidelidade 0,742, correção 0,266, citação 0,06 / 0,20, nota do juiz 4,0, as duas premissas falsas respondidas) foi descartada. O Gemma 2 não tem conserto, porque a janela é de 8k; a alternativa que cabe na 4090 é o `gemma3:12b`, com 128k de janela, rodado a 32768.

Nos 10 pares. Só a última linha, o Gemma 2, é truncada; as outras quatro viram os 30 chunks:

| Gerador | Contexto que o modelo viu | Fidelidade | Correção factual | Citação (precisão / revocação) | Latência média | Nota do juiz |
|---|---|:---:|:---:|:---:|:---:|:---:|
| Sabiá 4 | 30 chunks | 0,968 | 0,404 | 0,56 / 0,65 | 4,1 s | 6,1 |
| GPT 5.2 | 30 chunks | 0,989 | 0,516 | 0,60 / 0,50 | 7,2 s | 5,9 |
| Qwen 3 14B | 30 chunks (`num_ctx` 32768) | 0,932 | 0,266 | 0,48 / 0,45 | 13,1 s | 5,7 |
| Gemma 3 12B | 30 chunks (`num_ctx` 32768) | 0,939 | 0,309 | 0,24 / 0,30 | 8,7 s | 5,9 |
| Gemma 2 9B | truncado, ~4 mil tokens | 0,647 | 0,311 | 0,00 / 0,00 | 7,2 s | 4,2 |

- **Fidelidade e correção factual** são RAGAS e a média exclui as abstenções (8 respostas avaliadas por modelo; o Gemma 2 não se absteve e tem 10). A nota do juiz é outra régua, de 0 a 10.
- **Fidelidade fica alta (0,93 a 0,99) com o contexto inteiro.** O que separa os modelos é a correção factual: Sabiá 0,404 e GPT 0,516 contra 0,27 e 0,31 dos dois locais.
- **Abstenção.** Sabiá, GPT, Qwen e Gemma 3 usaram a frase de abstenção nas duas premissas falsas. O Gemma 2 truncado respondeu as duas.
- **Citação.** Qwen e Gemma 3 citaram acórdão fora do contexto recuperado (3 e 2 citações). Sabiá e GPT, nenhuma. No `multi_hop-004` os modelos ficam com revocação zero, porque 469/2026 e 470/2022 não vieram nos 30 chunks.
- **Qwen contra Gemma 3.** Com 10 pares e 8 notas por modelo, a diferença entre os dois não é distinguível. A comparação só ganha força com o Golden de ~100.
- **Custo.** A rodada original custou US$ 9,44 de RAGAS. Refazer o Qwen e rodar o Gemma 3 custou mais US$ 4,07. O juiz (próxima caixa) custou US$ 0,86 nas 50 respostas.

**Nota do juiz.** Uma chamada do Claude Opus 4.5 por resposta, 50 no total (10 por gerador), sem RAGAS. A régua é 0 a 10, diferente da fração 0 ou 1 da fidelidade. Médias: Sabiá 6,1, GPT 5,9, Gemma 3 5,9, Qwen 5,7, Gemma 2 truncado 4,2. O Qwen subiu de 4,0 para 5,7 só por receber o contexto inteiro. Custo US$ 0,86. Arquivo `data/avaliacao/juiz_geradores_piloto_k30.jsonl`. A caixa acima continua aberta: falta a mesma comparação nos ~100.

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
- [ ] **Cálculo das métricas**

| Dimensão | Métricas | Código |
|---|---|:---:|
| 🔎 Recuperação | Recall@K, Hit@K, MRR, todos no nível do acórdão | 🟢 |
| ✍️ Geração | Fidelidade ao contexto (RAGAS `Faithfulness`), correção factual (RAGAS `FactualCorrectness`), exatidão da citação | 🟢 |
| 🛡️ Segurança | Taxa de alucinação por afirmação e por resposta; taxa de abstenção correta e indevida | 🟢 |
| 💰 Viabilidade | Latência por consulta; custo por mil consultas (API vs. aquisição e energia da RTX 4090) | ⏳ |
| 👩‍⚖️ Confiabilidade | Conferência manual de uma amostra das notas do LLM-juiz, com taxa de falsa confirmação do juiz | ⏳ |

<p align="center">
  <img src="assets/avaliacao.svg" alt="Avaliação: se a resposta é abstenção, entra na taxa de abstenção; senão, passa pela exatidão da citação em código e pelas métricas Faithfulness e FactualCorrectness do RAGAS, que alimentam a taxa de alucinação e a conferência manual" width="100%">
</p>

### Glossário para a apresentação

- **Baseline.** A medição de partida, feita antes das melhorias. As rodadas seguintes se comparam com ela.
- **K.** Quantas posições do resultado entram na conta. K = 10 é o top dez. K = 30 são as trinta primeiras.
- **Recall@K.** Dos acórdãos que a resposta deveria citar, a porcentagem que aparece nessas K posições. Dois acórdãos no gabarito e um só no top dez dão Recall@10 = 50%.
- **Hit@K.** Indica se pelo menos um acórdão do gabarito aparece no top K. Basta um.
- **Fidelidade.** Métrica do RAGAS, primeira coluna do dashboard. O Opus quebra a resposta em frases curtas. Cada frase recebe 0 ou 1: 1 se dá para tirar a frase direto do enunciado. A nota é a fração de 1, só no que foi escrito.
- **Correção factual.** Métrica do RAGAS, segunda coluna do dashboard. A mesma régua de 0 ou 1, e também cobra o pedaço do enunciado que a resposta omitiu.
- **Multi-hop.** Pergunta que exige cruzar dois ou mais acórdãos. Um documento sozinho não responde.
- **Caso de borda.** Pergunta que exige uma informação que o texto do corpus não traz. O exemplo é o Acórdão 469/2026-Plenário: a pergunta pede certidão de acervo técnico do Crea, e esse texto fala de inscrição no conselho, sem essas palavras. A limitação é do corpus. O pipeline devolve os trechos que o índice contém.
- **Produção hoje.** Busca híbrida (palavras-chave junto com busca por significado), um rerank com o modelo BGE, K = 30, sem reescrever a pergunta.

<details open>
<summary><b>📐 Definições das métricas</b> — para não haver ambiguidade no relatório</summary>

- **Recall@K** — fração dos acórdãos do gabarito entre os K primeiros acórdãos recuperados. Vários chunks do mesmo acórdão contam uma vez só.
- **Hit@K** — 1 se ao menos um acórdão do gabarito aparece no top-K.
- **Exatidão da citação** — precisão e revocação das citações contra o gabarito, mais três contagens de erro:
  - citação sem colegiado, que é ambígua porque a numeração reinicia por colegiado;
  - citação de acórdão que não estava no contexto recuperado;
  - citação de acórdão que não existe no corpus.
- **Alucinação por afirmação** — fração das afirmações não sustentadas.
- **Alucinação por resposta** — fração das respostas com ao menos uma afirmação não sustentada.
- **Falsa confirmação do juiz** — entre as afirmações que a equipe marcou como não sustentadas, quantas o juiz aprovou. É o erro mais perigoso do juiz ([seção 8](#-8-o-que-a-literatura-muda-no-nosso-plano)).
- **Fidelidade** — RAGAS. Fração das frases da resposta marcadas com 1. O Opus pergunta, frase a frase, se dá para tirar aquilo direto do enunciado. 0 ou 1 por frase. Omitir um trecho não baixa esta nota.
- **Correção factual** — RAGAS, mode f1. A mesma marcação de 0 ou 1 nos dois sentidos: frases da resposta que estão no enunciado e frases do enunciado que a resposta trouxe. É a coluna que desce quando a resposta fica mais curta que o gabarito.
- **Origem** — fidelidade e correção factual vêm do RAGAS e a série dos 153 já rodou. Recall, citação, abstenção, latência e custo são código do projeto. No `/dashboard`, as duas do RAGAS têm cabeçalho de coluna com essa régua.
- **Abstenção** — respostas de abstenção não recebem nota de fidelidade: quase não têm afirmações, e a nota perderia o sentido. São avaliadas só pela taxa de abstenção. Nos 10 pares, Sabiá e GPT se abstiveram nas duas premissas falsas. O Qwen respondeu as duas.

</details>

- [ ] **LLM-as-a-Judge** 🟢 integração com o RAGAS pronta; a série dos 153 candidatos já rodou (16/12)
  - Modelo de maior porte, diferente dos avaliados, via API.
  - Uma amostra das notas conferida pela equipe. Ainda não feita.
  - O RAGAS entra como apoio. Os prompts desta rodada estão em `configs/prompts_ragas_pt/`, traduzidos pelo Opus e ainda sem revisão humana.

**Resultado.** Qwen 3 14B, juiz Claude Opus 4.5: fidelidade **0,814** e correção factual **0,738**, em `data/avaliacao/ragas_candidatos_v0.jsonl`. O dashboard arredonda para 0,81 e 0,74. A tabela tem cabeçalho: a primeira coluna é Fidelidade (fração das frases da resposta que o juiz achou no enunciado) e a segunda é Correção factual (também cobra o pedaço do enunciado que a resposta omitiu). A régua de cada frase é 0 ou 1.

**Por quê a média usa 138 e o conjunto tem 153.** Os 153 vêm de `data/golden/candidatos_v0.jsonl`. O script que os gerou usa `qwen3:14b` por padrão; a linha só anota “candidato gerado por LLM” e não grava o nome do modelo. 138 respostas receberam as duas notas. As 15 da variante `sem_respaldo` têm como resposta a frase fixa “Não encontrei, nos acórdãos recuperados, fundamento para responder a esta pergunta.” `ragas_pt.avaliar` devolve as duas notas vazias e não chama o juiz: a frase não afirma um entendimento do TCU, então não há afirmação para conferir. Elas entram na contagem e ficam de fora da média.

**Por quê o contexto não é a busca de produção.** Fidelidade e correção factual usam os enunciados da Jurisprudência Selecionada que o gerador recebeu (`enunciado_origem`). Não houve uma nova recuperação com K = 30.

**Por quê Sabiá e GPT não têm nota.** Não existe arquivo de candidatos desses modelos. Sem a resposta escrita, o RAGAS não tem o que medir. O que há deles é o teste curto de geração.

**Como rodou.** `scripts/avaliar_ragas_candidatos.py`, métricas Faithfulness e FactualCorrectness (mode f1). O SDK da Anthropic 2.21 recusou o argumento `temperature`, então a chamada foi sem temperatura. O saldo acabou no `busca_direta-033`; as linhas de erro não ficaram no arquivo, e a retomada fechou no `busca_direta-055`.

- [ ] **Análise por tipo de pergunta** — busca direta, multi-hop, evolução e fora de escopo.
- [ ] **Taxonomia de alucinações** — classificar os erros: número de acórdão inexistente, voto vencido tratado como decisão, entendimento superado apresentado como vigente etc.

### 🚀 Fase 5 — Entregas finais

- [ ] **Apresentação (19/12)** — slides e demonstração do assistente.
- [ ] **Relatório (08/01)** — ensaio ou artigo com método, resultados, taxonomia e guia de recomendações.
- [ ] **GitHub público (08/01)** — código, README com instruções de reprodução, configurações dos experimentos.
- [ ] **Hugging Face** — publicação do Golden Dataset.

---

## 💻 7. Código

O pacote Python fica em `src/tcu_pactum/`, com testes em `tests/` que rodam **sem GPU, sem corpus e sem chave de API**: usam acórdãos fictícios, um embedder falso e o Qdrant em memória. A CI do GitHub roda lint e testes a cada push.

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[dev,avaliacao]"
.venv/bin/pytest -q
```

<details open>
<summary><b>🗂️ Estrutura do repositório</b></summary>

```text
tcu-pactum-rag/
├── configs/                  configurações de experimento (YAML)
├── docs/                     proposta, este guia e diagramas
├── scripts/
│   └── gerar_diagramas.py    gera os SVGs de docs/assets/
├── src/tcu_pactum/
│   ├── schema.py             tipos compartilhados
│   ├── config.py             validação das configurações
│   ├── citacoes.py           extração de citações de acórdãos
│   ├── chunking.py           chunking fixo, estrutural e semântico
│   ├── embeddings.py         interface e sentence-transformers
│   ├── ingest/               CSVs do TCU, HTML, regime legal
│   ├── retrieval/            BM25, Qdrant, RRF, reranking, filtros
│   ├── generation/           prompt de sistema e contexto
│   └── evaluation/           métricas próprias e RAGAS em português
└── tests/                    testes sem GPU, corpus ou API
```

</details>

| Módulo | O que faz | Estado |
|---|---|:---:|
| `schema.py` | Tipos compartilhados: acórdão, enunciado, chunk, filtros, item do Golden Dataset | 🟢 |
| `config.py` + `configs/*.yaml` | Configuração validada antes de rodar; exige `num_ctx` nos modelos do Ollama e recusa campo com erro de digitação | 🟢 |
| `ingest/` | Leitura dos CSVs do TCU, HTML para parágrafos, marcação do regime legal | 🟢 |
| `chunking.py` | Chunking fixo, estrutural e semântico | 🟢 |
| `embeddings.py` | Interface de embeddings e implementação com sentence-transformers, com os prefixos que o E5 exige | 🟢 |
| `retrieval/` | BM25, busca densa no Qdrant, RRF, reranking, filtros por metadados e extração de filtros da pergunta | 🟢 |
| `generation/prompts.py` | Prompt de sistema e montagem do contexto | 🟢 |
| `generation/cliente.py` | Ollama, OpenAI, Maritaca, Anthropic; stream nativo Ollama/OpenAI; Maritaca e Anthropic em bloco | 🟢 |
| `scripts/piloto_juiz_golden.py` | Amostra estratificada + juiz Opus → `piloto_juiz_opus.jsonl` | 🟢 |
| `assistente/` | FastAPI `/api/perguntar` (**SSE**) + `/api/saude`; seletor por requisição; trechos sincronizados com o 1º token | 🟢 |
| `golden.py` + `scripts/gerar_golden.py` | Candidatos a partir dos enunciados | 🟢 |
| `citacoes.py` | Extração de citações de acórdãos em texto livre | 🟢 |
| `evaluation/` | Recall@K, Hit@K, MRR, exatidão da citação, abstenção e RAGAS com prompts em português | 🟢 |
| `web/` | UI React (pergaminho, fios, filtros, seletor, **consumo SSE** + rodapé ao vivo) | 🟢 |

**Ainda faltam:**

- [x] **Smoke Gemma 2 9B** — 15/12: cliente + `/api/perguntar` SSE; ~7 s, 301 tok out, ~58 tok/s, 10 trechos.
- [x] **Chave Anthropic + piloto juiz** — Opus julgou 20 pares; resultados em `piloto_juiz_opus.jsonl`.
- [x] **Golden — revisão humana do piloto** — 14 revisados, 10 assinados (ouro).
- [ ] **Golden — humano nos ~100** — até **08/01/2027**. Existem 126 pares (51 ouro, 75 prata); a fila de 40 e a amostra de 20 foram revisadas; se houver tempo, revisar o restante da prata.
- [ ] **Dashboard de curadoria** — tela na UI para registrar veredictos (depois da revisão do piloto).
- [x] **Janela de contexto dos geradores locais** — 20/12: Qwen refeito a 32768 e `gemma3:12b` no lugar do Gemma 2 nos experimentos; ver o piloto nos 10 pares.
- [ ] **Executor de experimentos** — com salvamento parcial e retomada. Deve gravar `num_ctx` e `tokens_entrada` por resposta e recusar a rodada se a entrada vier truncada.
- [ ] **Alinhar Sabiá 3 vs `sabia-4`** — pendência documentada; não corrigir agora.

Os desenhos saem de `python3 scripts/gerar_diagramas.py`. Muda o texto no script, não no SVG.

---

## 📚 8. O que a literatura muda no nosso plano

Notas de dezembro de 2026, para o grupo. Não é revisão bibliográfica do relatório.

### A busca limita o resto

No Legal RAG Bench ([arXiv 2603.01710](https://arxiv.org/abs/2603.01710)) o embedding mexeu mais na nota do que o LLM. Boa parte do que eles chamaram de alucinação era trecho errado recuperado. Por isso a 4090 entra primeiro no estágio 1.

O desenho que aparece nos guias da [Microsoft](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-information-retrieval) e do [LangChain](https://docs.langchain.com/oss/python/langchain/retrieval-optimization) é o nosso: BM25 com busca densa, RRF com k = 60, filtro antes de ordenar, uns 30 a 100 candidatos no cross-encoder e 5 a 10 no prompt. O reranker é o passo que mais sobe a qualidade. Num trabalho do SBPO 2026 com BGE-M3 e bge-reranker-v2-m3, a distância para o embedding da OpenAI ficou abaixo de 0,3% no Recall@10 ([pdf](https://proceedings.science/proceedings/sbpo-2026/paper/232884/download/fulltext_file1/galoa-proceedings-232884.pdf)).

### Chunking caro

Um teste de 2026 com oito estratégias e até 1 milhão de documentos ([arXiv 2608.16586](https://arxiv.org/abs/2608.16586)) não viu o chunking semântico, o late chunking nem o contextual por LLM ganharem de forma estável do corte simples, e a indexação fica bem mais lenta. O que prestou, e é barato, foi colocar o título do documento no chunk. Vamos manter o semântico no estágio 1 para medir, sem contar com ele. O cabeçalho com número, data e seção fica. O [contextual retrieval da Anthropic](https://www.anthropic.com/research/contextual-retrieval), que pede um resumo por chunk a um LLM, não cabe: o corpus está na casa de 40 a 80 milhões de tokens.

### Embedding em português

MTEB-PT ([Springer](https://doi.org/10.1007/978-3-032-39892-5_33)) e MTEB-BR ([arXiv 2607.04581](https://arxiv.org/abs/2607.04581)) mostram que o ranking multilíngue não prevê o resultado em português. Na recuperação do MTEB-PT o Qwen3-Embedding-0.6B ficou em 78,9 e o multilingual-E5-large em 74,5. No MTEB-BR o Qwen3-Embedding-8B empata com API paga. Vale pôr o Qwen3-Embedding (0.6B ou 4B, cabe na 4090) junto do BGE-M3 e do E5.

### JurisTCU

Já existe dataset de recuperação sobre o TCU: [JurisTCU](https://huggingface.co/datasets/LeandroRibeiro/JurisTCU), [artigo](https://link.springer.com/article/10.1007/s10579-025-09881-w). São 16.045 documentos da Jurisprudência Selecionada até junho de 2023 e 150 consultas com nota de relevância. Entra nos trabalhos relacionados. A diferença é que eles medem busca em enunciado; a gente mede resposta, citação e alucinação no inteiro teor, de 2021 a 2026, com a troca da 8.666 pela 14.133. Dá para usar as 150 consultas como um teste extra da busca.

### Alucinação

Em oito sistemas jurídicos a taxa foi de menos de 10% das respostas até quase metade ([arXiv 2608.14210](https://arxiv.org/abs/2608.14210)). Modelo de 8B ficou no pior lado, e pergunta com premissa falsa foi a que mais induziu erro. Por isso o Golden Dataset tem esse tipo (Fase 2) e a gente conta alucinação por afirmação e por resposta (Fase 4).

O juiz também confirma coisa que o texto não diz. Achar que o respaldo não está lá é mais difícil do que achar uma contradição, e citação inventada porém plausível derruba o acerto ([PARCEL, arXiv 2610.10971](https://arxiv.org/abs/2610.10971)). Na amostra que a equipe revisar, vale anotar quantas afirmações sem respaldo o juiz aprovou.

Sem busca, citação exata quase não sai, e mandar o modelo se abster diminui a invenção sem aumentar o acerto ([LegalCiteBench, arXiv 2605.10186](https://arxiv.org/abs/2605.10186)). A citação a gente confere no código.

Nota única de ponta a ponta esconde regressão de busca quando o gerador compensa ([Galtea](https://galtea.ai/blog/production-rag-evaluation)). Os dois estágios separam isso. Cada rodada grava config, versão do Golden Dataset, versão dos modelos e o commit.

### RAGAS e framework

RAGAS [0.4.4, de 14/11/2026](https://github.com/vibrantlabsai/ragas/releases/tag/v0.4.4), API `ragas.metrics.collections`. A API antiga sai na 1.0. Faithfulness diz se a frase está no trecho recuperado, não se está certa; por isso vai junto com FactualCorrectness, que compara com a resposta de referência. A variante HHEM é um classificador treinado em inglês, fica de fora. A documentação do RAGAS 0.4 pede temperatura explícita no Claude porque a biblioteca não a enviava. Na rodada de 16/12 o SDK da Anthropic 2.21 recusou esse argumento, e a chamada seguiu sem temperatura.

LangChain, LlamaIndex e código direto, com a mesma busca e o mesmo prompt, mandam a mesma requisição ([comparativo](https://thetechboss.com/langchain-vs-llamaindex-vs-custom-rag/)). O que muda é padrão escondido (abstenção, quantas tentativas) e uns 4 a 24 ms. Num benchmark isso vira variável solta. Ficamos com código nosso e usamos sentence-transformers, qdrant-client e RAGAS como biblioteca, não como framework.

---

## 📅 9. Calendário sugerido

Sugestão de distribuição das fases nos prazos da disciplina; não consta da proposta e deve ser ajustada pelo grupo.

<p align="center">
  <img src="assets/cronograma.svg" alt="Calendário de 22/11/2026 a 08/01/2027, com marcos em 19/12 (apresentação) e 08/01 (relatório e GitHub)" width="100%">
</p>

| Período | Foco |
|---|---|
| 21/11 | 📨 Envio da proposta |
| 22/11 – 29/11 | 🧹 Fase 1: coleta, recorte, marcação do regime legal e limpeza |
| 30/11 – 06/12 | 📚 Fase 2 (primeira versão do Golden Dataset) e início da Fase 3 (chunking e indexação) |
| 07/12 – 13/12 | 🔧 Pipeline completo, teste-piloto e estágio 1 |
| 14/12 – 18/12 | 🧪 Assistente com SSE pronto; preparação da apresentação (RAG ao vivo) |
| **19/12 (sáb.)** | 🎤 **Apresentação — RAG funcionando** (Golden completo não bloqueia este marco) |
| 20/12 – 03/01 | 🧪 Estágio 2, revisão híbrida do Golden, análise de erros |
| 04/01 – 07/01 | 📝 Relatório, limpeza do repositório, publicação do dataset |
| **08/01** | 🏁 **Relatório, Golden ~100 revisado e GitHub** |

No dia **19/12** o marco é o **assistente RAG ao vivo** (busca + geração + UI). O Golden fechado (~100) fica para **08/01**, com pré-filtro automático e revisão manual enxuta. Em 20/12 o `golden_v0.jsonl` tem 51 ouro e 75 prata; a prata tem taxa de erro estimada pela amostra de 20.

---

## 👥 10. Equipe e papéis

| Integrante | Responsabilidade |
|---|---|
| **Alexandre Ferreira Ponte** | 🧭 Coordenação, desenho do benchmark e curadoria do Golden Dataset |
| **Elisangela Osório** | 🧹 Coleta, limpeza e chunking do corpus; 📏 avaliação (métricas e LLM-as-a-Judge) e análise de erros |
| **Renê Estevam Deckers** | 🔎 Pipeline de recuperação (indexação, busca híbrida, reranking), 🤖 geração com LLMs e 🖥️ execução dos experimentos na GPU |

> [!NOTE]
> Assistente (API + UI) implementado na máquina da GPU; responsável operacional: Renê.

---

## 🚨 11. Riscos e como lidar

| Risco | Mitigação |
|---|---|
| 🎓 Sem validação externa | A validação por especialistas é extensão opcional; o gabarito parte dos enunciados do TCU e a equipe revisa os pares (meta; em 20/12, 51 de 126 têm revisão humana, os outros são prata) |
| 🖥️ Infraestrutura concentrada em uma única GPU | Execução em lote com salvamento parcial; modelos limitados a 24 GB; GPU em nuvem como contingência |
| 👩‍⚖️ Viés do LLM-juiz | Conferir manualmente uma amostra das notas; juiz diferente dos modelos avaliados |
| 🔒 LGPD e ética | Só decisões públicas; acórdãos sigilosos não estão na base aberta |
| ⏱️ Prazo curto até a apresentação | Priorizar o assistente e o estágio 1; reduzir o número de modelos antes de reduzir a qualidade do Golden Dataset |
| 🏋️ Carga concentrada em uma pessoa | Recuperação, geração e GPU estão com o Renê; redistribuir parte da geração ou do assistente |

---

## 🧭 12. Decisões em aberto

- [ ] **Divisão de papéis** — confirmação pelo grupo.
- [x] **Tecnologia do assistente** — React e FastAPI. Sem NestJS: o trabalho pesado já está em Python, e um segundo backend só repassaria a chamada.
- [x] **Assistente** — implementado (`web/` + `assistente/`); demo na apresentação.
- [x] **Qdrant ou FAISS** — **Qdrant** (filtra por metadados na busca).
- [x] **LangChain ou LlamaIndex** — nenhum dos dois; código próprio + sentence-transformers, qdrant-client e RAGAS.
- [ ] **Qwen3-Embedding** — incluir entre os embeddings do estágio 1 ([seção 8](#-8-o-que-a-literatura-muda-no-nosso-plano)).
- [~] **Modelos e versões** — fixados no YAML/UI: `qwen3:14b`, `gemma2:9b`, `sabia-4`, `gpt-5.2`; juiz `claude-opus-4-5`.
- [ ] **Sabiá 3 vs Sabiá 4** — proposta cita 3; código usa `sabia-4`. Confirmar na Maritaca e alinhar docs/código.
- [x] **Juiz** — Claude Opus 4.5 (`claude-opus-4-5`) com `ANTHROPIC_API_KEY` local; piloto 20 concluído.
- [ ] **Especialistas** — se haverá validação externa (plus) e quem seriam.
- [ ] **Relatório** — formato: ensaio ou artigo.
- [ ] **Corte interno** — data para enviar experimentos à GPU antes de 19/12.
