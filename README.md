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
> Projeto final de IA Generativa / LLMs (Prof. Marcelo Pita). **Estado em 15/12/2026:** corpus + índice BGE (**4.903**); assistente **SSE**; geração OK (Qwen, Gemma 2, Sabiá 4, GPT 5.2). Golden: piloto juiz **Opus** em 20 pares (11 aceita / 8 rejeita / 1 dúvida) — **próximo:** revisão humana; meta ~100 em **08/01**. **19/12:** demo RAG. Detalhe em [docs/PROJETO.md](docs/PROJETO.md).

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

Todos os pares são revisados pela equipe.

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
| 🏠 Leve | Gemma 2 9B | `gemma2:9b` (`num_ctx=8192`) | Ollama (4090) | smoke 15/12 OK (~58 tok/s no RAG) |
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

- **Capacidade:** Qwen 3 14B com folga; Gemma 2 9B como leve (`num_ctx=8192`) para caber na 4090.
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
- [~] Golden Dataset (153 candidatos; piloto Opus 20 feito; **revisão humana do piloto agora**; ~100 até **08/01**)
- [x] Pipeline RAG mapeado em 3 momentos (ingestão → indexação → consulta online)
- [x] Assistente (FastAPI + React; SSE; timeout 180s; Maritaca sem stream nativo)
- [x] Juiz Opus via API (chave local) + script `scripts/piloto_juiz_golden.py`
- [ ] Experimentos (estágios 1 e 2)
- [x] Segredos fora do Git (`.gitignore` bloqueia `.env`)
- [ ] Apresentação do RAG funcionando (**19/12/2026**, sábado)
- [ ] Relatório final, Golden revisado e publicação (**08/01/2027**)

## 📁 Documentos

| Arquivo | Conteúdo |
|---|---|
| [docs/Proposta_Projeto_RAG_TCU_v2.pdf](docs/Proposta_Projeto_RAG_TCU_v2.pdf) | Proposta de projeto (versão atual) |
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
