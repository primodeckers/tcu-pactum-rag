<p align="center">
  <img src="docs/assets/banner.svg" alt="TCU-Pactum-RAG: benchmark aberto de RAG para a jurisprudência do TCU" width="100%">
</p>

<p align="center">
  <img alt="Status" src="https://img.shields.io/badge/status-em%20constru%C3%A7%C3%A3o-F2C14E?style=for-the-badge">
  <img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-2F5496?style=for-the-badge">
  <img alt="Idioma" src="https://img.shields.io/badge/idioma-portugu%C3%AAs-14254A?style=for-the-badge">
  <img alt="Dados abertos do TCU" src="https://img.shields.io/badge/dados-abertos%20do%20TCU-2E8B57?style=for-the-badge">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="Ollama" src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white">
  <img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black">
  <img alt="NVIDIA RTX 4090" src="https://img.shields.io/badge/NVIDIA-RTX%204090%2024%20GB-76B900?style=flat-square&logo=nvidia&logoColor=white">
  <img alt="RAG" src="https://img.shields.io/badge/RAG-h%C3%ADbrido%20%2B%20reranking-8A2BE2?style=flat-square">
</p>

<p align="center">
  <a href="#-o-problema">Problema</a> •
  <a href="#-o-que-vamos-entregar">Entregas</a> •
  <a href="#-arquitetura">Arquitetura</a> •
  <a href="#-etapas-do-projeto">Etapas</a> •
  <a href="#-modelos">Modelos</a> •
  <a href="#-avaliação">Avaliação</a> •
  <a href="#-cronograma">Cronograma</a> •
  <a href="#-equipe">Equipe</a>
</p>

---

> [!NOTE]
> Projeto final de IA Generativa / LLMs (Prof. Marcelo Pita). **Estado em 29/12/2026:** corpus + índice BGE (**4.903** acórdãos); assistente **SSE** e painel; Golden com **64 pares ouro** (revisão humana) e **61 prata** (só o juiz Opus). Busca de produção: **Recall@30 = 0,83** e Hit@30 = 0,94 nos ouro. Geradores nos 51 ouro (juiz `gpt-6.3-astra`): **GPT 5.2 8,1**, Sabiá 4 7,6, Qwen 3 14B 6,3, Gemma 3 12B 5,4. Taxonomia de erros e custo por mil consultas no [rascunho do relatório](docs/RELATORIO.md). **Pendente:** leitura humana de 5 pares reescritos e conferência da taxonomia; entrega em **08/01/2027**. Como rodar: seção [Como reproduzir](#-como-reproduzir). Detalhe em [docs/PROJETO.md](docs/PROJETO.md).

## 🎯 O problema

Os acórdãos do **Tribunal de Contas da União (TCU)** orientam gestores, pregoeiros, agentes de contratação e auditores de todo o país. Consultá-los é trabalhoso: as decisões são longas, divididas em Relatório, Voto e Acórdão, e o entendimento do Tribunal muda com o tempo.

Assistentes com LLMs aceleram essa consulta, mas erram de formas graves no contexto jurídico:

| | Tipo de erro | Exemplo |
|---|---|---|
| 🔢 | Citação inventada | Número de acórdão que não existe |
| ⚖️ | Voto vencido como decisão | Atribuir ao acórdão o conteúdo de um voto que perdeu |
| 🕰️ | Entendimento superado | Apresentar como vigente uma posição já revista |

A técnica de **RAG** (Geração Aumentada por Recuperação) reduz esses erros ao ancorar a resposta em documentos recuperados. Falta evidência, em português, de qual configuração funciona melhor para a jurisprudência de controle externo.

> [!IMPORTANT]
> **Pergunta de pesquisa:** em que medida arquiteturas de RAG, especialmente com modelos abertos executados localmente, conseguem recuperar e sintetizar a jurisprudência do TCU com fidelidade normativa, baixo índice de alucinação e custo viável para órgãos públicos?

Há ainda um dilema próprio da Administração Pública: modelos proprietários via API tendem a responder melhor, enquanto modelos abertos em máquina local favorecem soberania de dados, conformidade com a LGPD e previsibilidade de custos.

## 📦 O que vamos entregar

| | Entrega | Descrição |
|---|---|---|
| 💬 | **Assistente de consulta** | Pergunta em linguagem natural, resposta com os acórdãos citados |
| 📚 | **Benchmark TCU-Pactum-RAG** | No mínimo 100 pares pergunta–resposta revisados pela equipe (meta de até 250), publicados no Hugging Face |
| 🔧 | **Pipeline reprodutível** | Ingestão, indexação, recuperação, geração e avaliação em código aberto |
| 📊 | **Comparativo empírico** | Qualidade, latência e custo: APIs × modelos abertos em uma RTX 4090 |
| 🧭 | **Taxonomia de alucinações jurídicas** | Catálogo dos tipos de erro observados |
| 📘 | **Guia prático** | Recomendações para adoção segura de RAG na Administração Pública |

## 🏗 Arquitetura

O pipeline é modular: cada etapa pode ser trocada por configuração, o que permite comparar variações sobre o mesmo conjunto de perguntas.

```mermaid
flowchart LR
    A[("📂 Dados abertos<br/>do TCU")] --> B["🧹 Ingestão e<br/>pré-processamento"]
    B --> C["✂️ Chunking"]
    C --> D[("🗂 Índice vetorial<br/>+ BM25")]
    Q(["❓ Pergunta"]) --> E["🔎 Recuperação<br/>híbrida"]
    D --> E
    E --> F["🥇 Reranking"]
    F --> G["🤖 Geração<br/>com LLM"]
    G --> H(["📝 Resposta com<br/>acórdãos citados"])
    H --> I["📏 Avaliação"]
    GD[("📚 Golden<br/>Dataset")] --> I
```

## 🗺 Etapas do projeto

### 1️⃣ Coleta e corpus

Tudo parte de dados públicos, em CSV, do Portal de Dados Abertos do TCU (seção Jurisprudência).

| Fonte | Conteúdo |
|---|---|
| Acórdãos (inteiro teor) | Relatório, Voto e Acórdão, com número/ano, colegiado, relator, data da sessão, tipo de processo e assunto |
| Jurisprudência Selecionada | Enunciados que resumem entendimentos, ligados ao acórdão de origem e indexados por área, tema e subtema |
| Súmulas e Respostas a Consultas | Entendimentos consolidados |
| Normas de referência | Leis nº 14.133/2021 e nº 8.666/1993 |

**Recorte:** licitações e contratos, de 2021 a 2026, com prioridade para decisões de mérito do Plenário e das Câmaras. O período cobre a transição da Lei 8.666 para a Lei 14.133; cada acórdão será marcado com o regime legal que aplica.

| Componente | Estimativa | Confirmado (14/12/2026) |
|---|---|---|
| Acórdãos do recorte | 3.000 a 5.000 | **4.903** indexados (BGE-M3, Voto + Acórdão) |
| Enunciados da Jurisprudência Selecionada | 1.000 a 2.000 | base dos 153 candidatos Golden |
| Texto total | ≈ 40 a 80 milhões de tokens | a medir no relatório |
| Chunks indexados | ≈ 100 mil a 300 mil | índice em `data/indices/` (fora do Git) |

### 2️⃣ Golden Dataset

Conjunto de perguntas com resposta de referência e acórdãos de suporte. Os enunciados da Jurisprudência Selecionada servem de ponto de partida, porque já trazem o acórdão de origem como gabarito de recuperação. As perguntas são geradas com apoio de LLM e revisadas por pessoas.

```mermaid
pie showData
    title Composição prevista do Golden Dataset (%)
    "Busca direta" : 35
    "Síntese multi-hop" : 25
    "Evolução jurisprudencial" : 20
    "Fora de escopo" : 20
```

| | Tipo | O que testa |
|---|---|---|
| 🎯 | Busca direta | Enunciado presente em um único acórdão |
| 🔗 | Síntese multi-hop | Cruzamento de dois ou mais acórdãos (regra geral + exceção) |
| 🕰️ | Evolução jurisprudencial | Mudança de entendimento, inclusive na transição da 8.666 para a 14.133 |
| 🚫 | Fora de escopo | Pergunta sem respaldo na base; mede se o modelo se abstém ou inventa |

A meta é que todos os pares sejam revisados pela equipe. Em 20/12/2026 o `golden_v0.jsonl` tem dois níveis: **51 ouro**, revisados por humano, e **75 prata**, aceitos só pelo juiz Opus (campo `nivel`). Na amostra de 20 da prata, 0 rejeitados e 5 editados. Os resultados devem separar os dois níveis. Detalhes em `data/golden/CURADORIA.md`.

**Critérios do juiz.** O Opus devolve só JSON: `aceita`, `rejeita` ou `duvida`, uma nota de 0 a 10 e um motivo curto. A nota não vira veredicto sozinha. No pré-filtro de 20 pares (`scripts/piloto_juiz_golden.py`) ele exige pergunta clara, resposta fiel aos acórdãos de suporte, tipo coerente e, no fora de escopo, abstenção ou ausência de respaldo. A amostra segue a ordem do arquivo: 7 buscas diretas, 5 multi-hop, 4 evoluções e 4 fora de escopo. No rejulgamento dos 10 publicados, o suporte também precisa estar entre os chunks recuperados, senão o veredicto não aceita o par. O corpus é 2021–2026. Detalhe em [docs/PROJETO.md](docs/PROJETO.md).

> [!TIP]
> **Extensão opcional:** havendo disponibilidade, uma amostra será validada por especialistas externos, com a concordância medida pelo kappa de Cohen ou de Fleiss.

### 3️⃣ Pipeline RAG

<details open>
<summary><b>✂️ Chunking</b> — três estratégias comparadas</summary>

- Tamanho fixo com sobreposição
- Estrutural, por seção e parágrafo numerado
- Semântico

Todo chunk carrega número do acórdão, colegiado, data e seção de origem.
</details>

<details open>
<summary><b>🗂 Indexação</b></summary>

- Embeddings densos multilíngues: BGE-M3 e multilingual-E5-large
- Base vetorial: Qdrant ou FAISS
- Índice lexical BM25
</details>

<details open>
<summary><b>🔎 Recuperação</b> — quatro variantes</summary>

1. Vetorial pura
2. Híbrida BM25 + densa, com fusão por Reciprocal Rank Fusion
3. Híbrida com reranking por cross-encoder (bge-reranker-v2-m3)
4. Filtros por metadados (data, colegiado), para perguntas de evolução jurisprudencial
</details>

<details open>
<summary><b>🤖 Geração</b></summary>

O prompt exige três coisas do modelo:

- citar o número do acórdão que sustenta cada afirmação;
- usar apenas o contexto recuperado;
- declarar que não há respaldo quando a base não responde à pergunta.
</details>

### 4️⃣ Experimentos em dois estágios

Combinar todas as opções de chunking, recuperação e modelos geraria dezenas de configurações. Os experimentos são divididos para manter a matriz executável:

```mermaid
flowchart TD
    P["🧪 Teste-piloto<br/>cerca de 20 perguntas, mede tempos na GPU"] --> S1
    S1["Estágio 1 — Recuperação<br/>todas as combinações de chunking, embeddings e busca<br/>métricas: Recall@K e MRR, sem gerar respostas"] --> T{"As 1 ou 2 melhores<br/>configurações"}
    T --> S2["Estágio 2 — Geração<br/>modelos abertos locais × proprietários via API<br/>métricas de geração, segurança e viabilidade"]
    S2 --> AN["🔬 Análise por tipo de pergunta<br/>e taxonomia de erros"]
```

Piloto de recuperação medido em 15/12/2026 (n=10, índice híbrido com um passe do reranker, sem geradores). Números em `data/avaliacao/recall_piloto_v0.json`.

**Baseline — Recall@10 = 0,60.** Hit@10 = 0,70, Recall@20 = 0,85, Recall@30 = 0,95, numa lista de 50 chunks. A pergunta multi-hop junta duas teses. A busca sobe o trecho que casa com a frase inteira e deixa o segundo acórdão mais abaixo, então o top dez cobre cerca de seis em cada dez acórdãos do gabarito e o corte 30, ainda nessa lista longa, chega a 0,95.

**Expansão — Recall@10 = 0,75.** Hit@10 = 0,80. A pergunta é partida nas orações (`e quais/como/…`), o `gemma2:9b` escreve uma linha de busca e as listas se fundem. Cada oração acha o seu acórdão, e o top dez sobe. Recall@20 cai para 0,80 e Recall@30 para 0,85: a fusão reordena a lista e acórdãos que já estavam perto da posição 20–30 descem ou saem.

**Segundo passe do reranker — Recall@10 = 0,70.** Hit@10 volta a 0,70. O `BAAI/bge-reranker-v2-m3` repontua só os 30 chunks do topo fundido, contra a pergunta original. Quem a expansão tinha deixado fora desse pool não é reavaliado, e a frase inteira desfaz parte do ganho das orações. Fica entre a baseline (0,60) e a expansão (0,75). Não entrou no assistente.

**Produção — Recall@30 = 0,85.** Hit@30 = 0,90. A consulta devolve 30 chunks (cerca de 22 acórdãos), com um passe do BGE e sem reescrever a pergunta. O 0,95 pedia 50 chunks. Nos 30 da consulta, o 519/2025 entra na posição 18; 2939/2021, 470/2022 e 469/2026 ficam de fora.

**Golden v0 — Recall@30 = 0,83 nos ouro.** A mesma rota de produção nos 49 pares ouro com acórdão de suporte (só os 2 `sem_respaldo` de abstenção ficam sem gabarito de busca; recalculado em 29/12 a partir dos 30 chunks gravados): Recall@10 = 0,74, Hit@30 = 0,94, MRR = 0,66. As comparações sem reranker e com 50 chunks abaixo são da rodada de 20/12, com 47 pares. Na prata (64 pares com gabarito), Recall@10 = 0,81 e Recall@30 = 0,88. Por tipo, nos ouro: busca direta 0,94, multi-hop 0,82, premissa falsa 1,00 e **evolução 0,50**: em 7 dos 8 pares de evolução o acórdão antigo, da 8.666, fica fora dos 30 chunks. Em 6 deles a pergunta cita a Lei 14.133 e o filtro de regime extraído da pergunta tira os acórdãos só da 8.666; sem o filtro, eles continuam fora. Sem o reranker o Recall@30 é quase o mesmo (0,81) e o MRR cai para 0,59; com 50 chunks o Recall@30 vai a 0,86. Script `scripts/avaliar_recall_golden.py`; artefatos `data/avaliacao/recall_golden_v0_ouro.json` e `recall_golden_v0_prata.json`.

**Rejulgamento — 4 vereditos passaram a aceita.** Com essa busca, o Opus reviu os 10 pares publicados (`data/golden/piloto_juiz_revalidacao_k30.jsonl`). O funil segue 153 → 20 → 14 → 10. `busca_direta-005` (rejeita → aceita): 318/2026 em 1º confirma o parcelamento. `multi_hop-001` (rejeita → aceita): 894/2021 na posição 3 e 2613/2026 na 12. `multi_hop-003` (dúvida → aceita): 1002/2026 em 1º e 878/2026 na 6. `premissa_falsa-001` (rejeita → aceita): 4668/2026-Segunda Câmara na posição 6 confirma a refutação da premissa.

**`multi_hop-004` continua rejeita.** 469/2026 e 470/2022 não vieram nos 30 chunks, e o juiz não valida a resposta.

**Limitações conhecidas.** Caso de borda: o 469/2026 está no índice, e o texto fala de inscrição no conselho (art. 67 da Lei 14.133), sem “certidão de acervo técnico” nem “Crea”. A pergunta exige esse vocabulário. A limitação é do corpus; o pipeline devolve os trechos que o texto contém. No teste das duas correções, fora da produção, enriquecer o índice levou o 2939 do chunk 33 para o 1 e tirou o 470; reescrever a pergunta levou o 470 do chunk 38 para o 24 e tirou o 2939. Cada uma puxa um vocabulário e solta o outro. O 469 continua fora dos 50. Nenhuma entra na rota de produção.

### 5️⃣ Análise e entrega

- Cálculo das métricas e análise por tipo de pergunta
- Classificação dos erros na taxonomia de alucinações jurídicas
- Relatório final (ensaio ou artigo) com o guia de recomendações
- Publicação do código neste repositório e do dataset no Hugging Face

## 🤖 Modelos

Versões fixadas em `configs/exemplo_estagio2.yaml` e no seletor do assistente (`web/`):

| Categoria | Modelo | Tag / id | Onde roda | Situação (14/12) |
|---|---|---|---|---|
| 🏠 Aberto | Qwen 3 14B | `qwen3:14b` | Ollama (4090) | geração + streaming testados |
| 🏠 Leve | Gemma 3 12B | `gemma3:12b` (`num_ctx=32768`) | Ollama (4090) | 10 pares com os 30 chunks, 20/12 |
| 🏠 Leve (assistente) | Gemma 2 9B | `gemma2:9b` (`num_ctx=8192`) | Ollama (4090) | smoke 15/12 OK (~58 tok/s no RAG); fora dos experimentos, a janela não comporta K = 30 |
| ☁️ PT-BR | Sabiá 4 | `sabia-4` | Maritaca API | geração testada |
| ☁️ Proprietário | GPT 5.2 | `gpt-5.2` | OpenAI API | geração testada |
| 🧬 Embeddings | BGE-M3 (ativo); E5-large candidato | — | 4090 | índice atual em BGE-M3 |
| 🥇 Reranker | bge-reranker-v2-m3 | — | 4090 | no pipeline híbrido |
| 👩‍⚖️ Juiz | Claude Opus 4.5 | `claude-opus-4-5` | Anthropic API | piloto 20 OK (`piloto_juiz_opus.jsonl`) |

`Gemma 3 27B` foi removido do seletor, YAML, docs e Ollama (VRAM demais para a demo).

> [!WARNING]
> **Pendência (não corrigir às pressas):** o plano/proposta cita **Sabiá 3** na Maritaca; o código e o seletor usam **`sabia-4`**. Revisar o nome canônico na plataforma e alinhar código + docs depois.

Orquestração: código próprio (sem LangChain/LlamaIndex). RAGAS como apoio às métricas de geração.

## 🖥 Infraestrutura

Toda a parte local roda em uma única estação com **NVIDIA RTX 4090 de 24 GB de VRAM**: embeddings, reranking e inferência dos LLMs abertos. É um equipamento de consumo, ao alcance do orçamento de um órgão público, e por isso define o cenário de soberania de dados do estudo.

- **Capacidade:** Qwen 3 14B e Gemma 3 12B com `num_ctx=32768` cabem na 4090 com os 30 chunks (~23 mil tokens); o Gemma 2 9B (`num_ctx=8192`) só serve ao assistente, com K = 10.
- **Ollama:** `keep_alive=30m` no cliente local, para não descarregar o modelo entre consultas.
- **Comparabilidade:** a janela de contexto é configurada de forma explícita (`num_ctx` no YAML / por tag).
- **Execução:** rodadas em lote, por script, com salvamento de resultados parciais.
- **Contingência:** GPU equivalente alugada em nuvem, se a estação ficar indisponível.

## 📏 Avaliação

| | Dimensão | Métricas |
|---|---|---|
| 🔎 | Recuperação | Recall@K e MRR |
| ✍️ | Geração | Fidelidade ao contexto, correção factual, exatidão da citação |
| 🛡 | Segurança | Taxa de alucinação e taxa de abstenção correta |
| 💰 | Viabilidade | Latência por consulta e custo por mil consultas (API × aquisição e energia da GPU) |
| 🤝 | Confiabilidade | Conferência manual de uma amostra das notas do LLM-juiz |

**RAGAS nos 153 candidatos (16/12/2026).** Qwen 3 14B, juiz Opus: fidelidade 0,814 e correção factual 0,738, em `data/avaliacao/ragas_candidatos_v0.jsonl`. A média usa 138 respostas. As 15 de `sem_respaldo` repetem a frase de abstenção e ficam sem nota, porque essa frase não afirma um entendimento. O contexto foi o enunciado que o gerador recebeu, não uma busca nova com K = 30. Sabiá e GPT não entram: não há arquivo de candidatos deles. Os prompts em `configs/prompts_ragas_pt/` foram traduzidos pelo Opus e ainda não passaram por revisão humana. O dashboard mostra 0,81 e 0,74.

**Cabeçalhos no dashboard.** Em `/dashboard`, a tabela RAGAS separa os dois números. A primeira coluna se chama **Fidelidade** e diz: fração das frases da resposta que o juiz achou no enunciado. A segunda se chama **Correção factual** e diz: também cobra o pedaço do enunciado que a resposta omitiu.

**Origem.** Fidelidade e correção factual vêm do RAGAS e esta série já rodou. Recall, citação, abstenção, latência e custo são código do projeto. Nos 10 pares assinados, com a busca de produção e K = 30, Qwen, Sabiá e GPT já têm citação, abstenção e latência. O custo em dólar desses três continua zerado no cliente.

**Nota do juiz nas 50 respostas (refeita em 20/12/2026).** Uma chamada do Opus por resposta, sem RAGAS. A régua é 0 a 10: 10 é resposta sustentada com a citação certa, 0 é tese inventada ou premissa falsa confirmada. Médias: Sabiá 6,1, GPT 5,9, Gemma 3 5,9, Qwen 5,7, Gemma 2 truncado 4,2. O Qwen valia 4,0 quando ainda era truncado a 8,2 mil tokens. Arquivo `data/avaliacao/juiz_geradores_piloto_k30.jsonl`. Custo US$ 0,86. O Golden piloto tem **10 pares**, não 30. As 50 notas são cinco modelos vezes esses 10.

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

**A janela de contexto.** O prompt com os 30 chunks tem cerca de 23 mil tokens, e o Ollama avalia só metade de `num_ctx`. O Gemma 2 9B (`num_ctx` 8.192) avaliou 4.099 tokens, e o Qwen com `num_ctx` 16.384 avaliou 8.194: os dois foram truncados na primeira rodada. Em 20/12 o Qwen foi refeito com `num_ctx` 32.768, e o `gemma3:12b` entrou no lugar do Gemma 2. Sabiá, GPT, Qwen e Gemma 3 viram os 30 chunks; o Gemma 2 ficou na série só como contexto truncado, sem comparação direta. Fidelidade e correção factual (RAGAS) nos 10 pares: Sabiá 0,968 e 0,404, GPT 0,989 e 0,516, Gemma 3 12B 0,939 e 0,309, Qwen 0,932 e 0,266, Gemma 2 truncado 0,647 e 0,311. Nota do Opus de 0 a 10: Sabiá 6,1, GPT 5,9, Gemma 3 5,9, Qwen 5,7, Gemma 2 truncado 4,2. Com 10 pares, Qwen e Gemma 3 não se distinguem. RAGAS: US$ 9,44 na primeira rodada e mais US$ 4,07 na refeita; juiz US$ 0,86. Arquivo `data/avaliacao/ragas_geradores_piloto_k30.jsonl`.

**Régua.** Cada frase recebe 0 ou 1. O Opus quebra a resposta em frases curtas e pergunta se dá para tirar a frase direto do enunciado. 1 se dá, 0 se não dá. A nota do par é a fração de 1. Duas frases com 1 e uma com 0 dão 0,67. A fidelidade olha só as frases escritas. A correção factual também cobra o que ficou de fora.

### Glossário para a apresentação

- **Baseline.** A medição de partida, feita antes das melhorias. As rodadas seguintes se comparam com ela.
- **K.** Quantas posições do resultado entram na conta. K = 10 é o top dez. K = 30 são as trinta primeiras.
- **Recall@K.** Dos acórdãos que a resposta deveria citar, a porcentagem que aparece nessas K posições. Dois acórdãos no gabarito e um só no top dez dão Recall@10 = 50%.
- **Hit@K.** Indica se pelo menos um acórdão do gabarito aparece no top K. Basta um.
- **Fidelidade.** Métrica do RAGAS. Cada frase da resposta recebe 0 ou 1, conforme dê para tirá-la direto do enunciado. A nota é a fração de 1. É a primeira coluna do dashboard.
- **Correção factual.** Métrica do RAGAS, na mesma régua. Também cobra as frases do enunciado que a resposta omitiu. É a segunda coluna do dashboard.
- **Multi-hop.** Pergunta que exige cruzar dois ou mais acórdãos. Um documento sozinho não responde.
- **Caso de borda.** Pergunta que exige uma informação que o texto do corpus não traz. O exemplo é o Acórdão 469/2026-Plenário: a pergunta pede certidão de acervo técnico do Crea, e esse texto fala de inscrição no conselho, sem essas palavras. A limitação é do corpus. O pipeline devolve os trechos que o índice contém.
- **Produção hoje.** Busca híbrida (palavras-chave junto com busca por significado), um rerank com o modelo BGE, K = 30, sem reescrever a pergunta.

## 📅 Cronograma

As datas em destaque são os prazos da disciplina. A distribuição das fases entre elas é um planejamento do grupo e pode mudar.

```mermaid
gantt
    title TCU-Pactum-RAG — novembro de 2026 a janeiro de 2027
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Disciplina
    Proposta de projeto            :milestone, 2026-11-21, 0d
    Apresentação                   :milestone, 2026-12-19, 0d
    Relatório e GitHub             :milestone, 2027-01-08, 0d
    section Dados
    Coleta e corpus                :2026-11-22, 8d
    Golden Dataset (1ª versão)     :2026-11-30, 7d
    Revisão do Golden Dataset      :2026-12-20, 12d
    section Pipeline
    Chunking e indexação           :2026-11-30, 7d
    Recuperação e geração          :2026-12-07, 7d
    Assistente de consulta         :2026-12-10, 8d
    section Experimentos
    Piloto e estágio 1             :2026-12-07, 7d
    Estágio 2 (parcial)            :2026-12-14, 5d
    Estágio 2 (completo)           :2026-12-20, 12d
    section Entrega
    Análise de erros               :2026-12-27, 8d
    Relatório final                :2027-01-04, 4d
```

| Etapa | Entrega | Peso | Prazo |
|---|---|---|---|
| 1 | Definição das equipes | 0 | 15/11/2026 |
| 2 | Proposta de projeto | 1,0 | 21/11/2026 |
| 3 | Apresentação do projeto/sistema | 3,0 | 19/12/2026 |
| 4 | Relatório (ensaio ou artigo) | 4,0 | 08/01/2027 |
| 5 | Código e arquivos em GitHub público | 2,0 | 08/01/2027 |

## ✅ Andamento

- [x] Equipe definida
- [x] Proposta de projeto redigida
- [x] Coleta e corpus (4.903 acórdãos; índice BGE-M3)
- [~] Golden Dataset (153 candidatos; 51 ouro revisados por humano; 75 prata triados só pelo Opus; fila de 40 e amostra de 20 revisadas em 20/12; ~100 revisados até **08/01**)
- [x] Pipeline RAG mapeado em 3 momentos (ingestão → indexação → consulta online)
- [x] Assistente (FastAPI + React; SSE; timeout 180s; Maritaca sem stream nativo)
- [x] Juiz Opus via API (chave local) + script `scripts/piloto_juiz_golden.py`
- [ ] Experimentos (estágios 1 e 2)
- [x] Segredos fora do Git (`.gitignore` bloqueia `.env`)
- [ ] Apresentação do RAG funcionando (**19/12/2026**, sábado)
- [ ] Relatório final, Golden revisado e publicação (**08/01/2027**)

## 🔁 Como reproduzir

Rodado no Windows com uma RTX 4090 de 24 GB, Python 3.12 ou mais novo e o [uv](https://docs.astral.sh/uv/). Os dados brutos (`data/raw`), o corpus limpo, os índices e o `.env` não vão para o Git: baixe os CSVs de dados abertos do TCU (acórdão completo de 2021 a 2026 e jurisprudência selecionada) para `data/raw/` e copie `.env.example` para `.env` com as chaves das APIs que for usar (`OPENAI_API_KEY`, `MARITACA_API_KEY`, `ANTHROPIC_API_KEY`).

```powershell
uv sync --all-extras
.venv\Scripts\python.exe scripts\preparar_corpus.py          # CSVs -> data/processed/acordaos.jsonl (4.903 acórdãos)
.venv\Scripts\python.exe scripts\indexar.py                  # chunks + índice Qdrant (41.806 chunks)
.venv\Scripts\python.exe -m pytest tests -q                   # testes
```

Perguntar pela linha de comando, com a busca de produção (híbrida, reranqueamento, K = 30):

```powershell
.venv\Scripts\python.exe scripts\perguntar.py "É lícito exigir atestado acima de 50% do quantitativo?" --modelo qwen3:14b --num-ctx 32768
```

> [!WARNING]
> **Sempre use `--num-ctx 32768` com modelos locais.** Os 30 trechos somam cerca de 23 mil tokens. Com uma janela menor o Ollama corta a entrada em silêncio (medimos 8.194 tokens no Qwen com 16.384, e 4.099 no Gemma 2 com 8.192), e a comparação deixa de valer. Confira `tokens_entrada` nas respostas gravadas.

Rodar a avaliação nos pares ouro do Golden (em dois passos; o primeiro segura o Qdrant e a GPU):

```powershell
.venv\Scripts\python.exe scripts\avaliar_recall_golden.py --nivel ouro
.venv\Scripts\python.exe scripts\avaliar_geradores_piloto.py golden ouro recuperar
.venv\Scripts\python.exe scripts\avaliar_geradores_piloto.py golden ouro gerar
.venv\Scripts\python.exe scripts\julgar_respostas.py --rodada golden_v0_ouro --juiz openai:gpt-6.3-astra --esforco low --preco 8 40 --teto-usd 40
.venv\Scripts\python.exe scripts\recalcular_citacao.py        # precisão e revocação de citação, sem chamar modelo
.venv\Scripts\python.exe scripts\classificar_erros.py         # taxonomia de erros
.venv\Scripts\python.exe scripts\custo_por_mil.py --watts 350 --tarifa-kwh 0.90
.venv\Scripts\python.exe scripts\gerar_metricas_dashboard.py  # atualiza web/public/metricas.json
```

O juiz e os geradores de API **gastam crédito**: o `julgar_respostas.py` tem teto em dólares. O assistente e o painel: `uvicorn tcu_pactum.assistente.api:app --port 8000` e `npm run dev --prefix web` (rota `/dashboard`).

## 📁 Documentos

| Arquivo | Conteúdo |
|---|---|
| [docs/Proposta_Projeto_RAG_TCU_v2.pdf](docs/Proposta_Projeto_RAG_TCU_v2.pdf) | Proposta de projeto (versão atual) |
| [docs/RELATORIO.md](docs/RELATORIO.md) | Rascunho do relatório (artigo) |
| [docs/TAXONOMIA_ERROS.md](docs/TAXONOMIA_ERROS.md) | Taxonomia de erros dos quatro geradores nos 51 pares ouro |
| [docs/PROJETO.md](docs/PROJETO.md) | Guia de trabalho: tarefas por fase, calendário, riscos e decisões em aberto |
| [docs/Proposta_Projeto_RAG_TCU.pdf](docs/Proposta_Projeto_RAG_TCU.pdf) | Proposta original, mantida como histórico |

## 👥 Equipe

| Integrante | Papel principal |
|---|---|
| **Alexandre Ferreira Ponte** | Coordenação, desenho do benchmark e curadoria do Golden Dataset |
| **Elisangela Osório** | Coleta, limpeza e chunking do corpus; avaliação e análise de erros |
| **Renê Estevam Deckers** | Pipeline de recuperação, geração com LLMs e execução dos experimentos na GPU |

## ⚖️ Ética e dados

O corpus é composto apenas por decisões públicas, disponibilizadas pelo próprio TCU em formato aberto. Acórdãos sigilosos não constam da base. As respostas do assistente são apoio à pesquisa de jurisprudência e não substituem a leitura do acórdão nem a análise jurídica.

## 📄 Licença

Código sob licença [MIT](LICENSE).
