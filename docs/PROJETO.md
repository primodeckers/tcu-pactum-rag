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

🟢 já tem teste com dado fictício, falta o corpus. 🟡 tem uma parte. O ponto no canto do bloco do diagrama é a mesma coisa.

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
| 5 | Códigos e arquivos em GitHub público | 2,0 | **08/01/2027** | 🟢 Estrutura do pipeline e da avaliação pronta; falta rodar sobre o corpus |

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
| 🎓 Especialistas | Parte do escopo | Extensão opcional; a equipe revisa todos os pares |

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
- **Janela de contexto explícita** — definir `num_ctx` no Ollama, igual para todos os modelos locais; o padrão é pequeno e trunca o contexto recuperado sem avisar.
- **Teste-piloto primeiro** — cerca de 20 perguntas antes das rodadas completas, para medir o tempo por modelo.

> [!WARNING]
> **Plano B:** RTX 4090 alugada (RunPod ou Vast.ai), na faixa de US$ 0,30 a 0,90 por hora em novembro de 2026.

---

## 📋 6. Plano de trabalho

| Fase | Foco | Estado do código |
|---|---|---|
| [🧹 Fase 1](#-fase-1--coleta-e-corpus) | Coleta e corpus | 🟢 leitura, limpeza e regime legal |
| [📚 Fase 2](#-fase-2--golden-dataset) | Golden Dataset | 🟡 esquema pronto; geração de perguntas a fazer |
| [🔧 Fase 3](#-fase-3--pipeline-rag-e-assistente) | Pipeline RAG e assistente | 🟡 recuperação pronta; clientes dos LLMs e interface a fazer |
| [🧪 Fase 4](#-fase-4--experimentos-em-dois-estágios) | Experimentos em dois estágios | 🟡 métricas prontas; executor a fazer |
| [🚀 Fase 5](#-fase-5--entregas-finais) | Entregas finais | — |

### 🧹 Fase 1 — Coleta e corpus

- [ ] **Download dos CSVs** — Portal de Dados Abertos do TCU, seção Jurisprudência: acórdãos de inteiro teor, Jurisprudência Selecionada, súmulas e respostas a consultas.
- [ ] **Leis de referência** — texto das Leis nº 14.133/2021 e nº 8.666/1993.
- [ ] **Recorte** — licitações e contratos, 2021–2026, decisões de mérito do Plenário e das Câmaras.
- [ ] **Regime legal** 🟢 código pronto
  - Marca cada acórdão com o regime que aplica: 8.666, 14.133 ou ambos.
  - A marcação usa menção explícita no Voto e no Acórdão, não no Relatório.
  - Falta conferir uma amostra à mão.
- [ ] **Limpeza e metadados** 🟢 código pronto
  - Preserva número/ano, colegiado, relator, data da sessão, tipo de processo e assunto.
  - O CSV de acórdãos já traz Relatório, Voto, Acórdão e Declaração de voto em colunas próprias, em HTML: não é preciso cortar o texto em seções, só converter o HTML em parágrafos.
  - Descarta acórdãos sigilosos e invalidados (coluna `SITUACAO`) e Acórdãos de Relação, que não têm relatório nem voto.
  - A coluna `MINISTROAUTORVOTOVENCEDOR` ajuda a identificar casos com voto vencido.
- [ ] **Volumes reais** — confirmar contra a estimativa:

  | Componente | Estimativa |
  |---|---|
  | Acórdãos do recorte | 3.000 a 5.000 |
  | Enunciados da Jurisprudência Selecionada | 1.000 a 2.000 |
  | Texto total | 40 a 80 milhões de tokens |
  | Chunks indexados | 100 mil a 300 mil |
- [ ] **Versionamento** — versionar o corpus limpo.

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

- [ ] **Geração das perguntas** — a partir dos enunciados da Jurisprudência Selecionada, com LLM e revisão humana; o acórdão de origem é o gabarito de recuperação.
- [ ] **Mínimo de 100 pares revisados** — respeitando a composição acima.
- [ ] **Registro de cada item** 🟢 esquema pronto
  - Campos: pergunta, resposta de referência, acórdãos de suporte, tipo de pergunta.
  - Esquema `ItemGolden` em `src/tcu_pactum/schema.py`.
- [ ] **Revisão em equipe** — todos os pares.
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

- [ ] **Geração** 🟡 prompt pronto, clientes dos LLMs a fazer
  - Citação obrigatória do número do acórdão, uso exclusivo do contexto recuperado e abstenção explícita quando não houver respaldo.
  - Separar alegação e voto vencido de decisão.
  - Ordenar entendimentos divergentes por data e apontar premissa falsa.
- [ ] **Modelos geradores** — versões exatas ainda a fixar (os nomes em `configs/exemplo_estagio2.yaml` são marcadores):

  | Categoria | Candidatos | Onde roda | Quantização |
  |---|---|---|---|
  | 🏠 Abertos | Llama, Qwen e Gemma, 7B–14B | Ollama, na 4090 | 4 ou 8 bits |
  | 🏠 Teto local | um modelo de 27B–32B | Ollama, na 4090 | 4 bits |
  | ☁️ Proprietários | um ou dois entre GPT, Claude e Gemini, mais o Sabiá | API | — |
  | 🧬 Embeddings | BGE-M3, multilingual-E5-large, Qwen3-Embedding | 4090 | — |
  | 🥇 Reranker | bge-reranker-v2-m3 | 4090 | — |
  | 👩‍⚖️ Juiz | modelo maior, diferente dos avaliados | API | — |
- [ ] **Assistente de consulta** — React na frente e FastAPI no mesmo processo do pipeline. A tela manda a pergunta e os filtros; a API devolve a resposta e os acórdãos citados.

### 🧪 Fase 4 — Experimentos em dois estágios

<p align="center">
  <img src="assets/estagios.svg" alt="Experimentos em dois estágios: teste-piloto, estágio 1 combina chunking, embedding e busca e mede Recall@K, Hit@K e MRR; as 1 ou 2 melhores configurações seguem para o estágio 2, que compara geradores abertos e proprietários; depois, análise por tipo de pergunta" width="100%">
</p>

- [ ] **Teste-piloto** — na GPU, com cerca de 20 perguntas, para medir tempos.
- [ ] **Estágio 1 · recuperação** — rodar todas as combinações de chunking, embeddings e recuperação e medir só Recall@K, Hit@K e MRR, sem gerar respostas.
- [ ] **Estágio 2 · geração** — fixar as uma ou duas melhores configurações de recuperação e comparar os modelos geradores.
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
- **Abstenção** — respostas de abstenção não recebem nota de fidelidade: quase não têm afirmações, e a nota perderia o sentido. São avaliadas só pela taxa de abstenção.

</details>

- [ ] **LLM-as-a-Judge** 🟢 integração com o RAGAS pronta
  - Modelo de maior porte, diferente dos avaliados, via API.
  - Uma amostra das notas conferida pela equipe.
  - O RAGAS entra como apoio, com os prompts traduzidos uma vez, revisados à mão e versionados em `configs/prompts_ragas_pt/`.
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
| `citacoes.py` | Extração de citações de acórdãos em texto livre | 🟢 |
| `evaluation/` | Recall@K, Hit@K, MRR, exatidão da citação, abstenção e RAGAS com prompts em português | 🟢 |

**Ainda faltam:**

- [ ] **Clientes dos LLMs** — Ollama, OpenAI, Anthropic, Google e Maritaca, com registro de tokens, latência e custo.
- [ ] **Executor de experimentos** — com salvamento parcial e retomada.
- [ ] **Golden Dataset** — geração das perguntas e ferramenta de revisão.
- [ ] **Assistente** — FastAPI em cima do pipeline e tela em React.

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

RAGAS [0.4.4, de 14/11/2026](https://github.com/vibrantlabsai/ragas/releases/tag/v0.4.4), API `ragas.metrics.collections`. A API antiga sai na 1.0. Faithfulness diz se a frase está no trecho recuperado, não se está certa; por isso vai junto com FactualCorrectness, que compara com a resposta de referência. A variante HHEM é um classificador treinado em inglês, fica de fora. Se o juiz for Claude, a temperatura tem que ir explícita: essa versão não manda.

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
| 14/12 – 18/12 | 🧪 Estágio 2 parcial, assistente e preparação da apresentação |
| **19/12** | 🎤 **Apresentação** |
| 20/12 – 03/01 | 🧪 Estágio 2 completo, revisão do Golden Dataset, análise de erros |
| 04/01 – 07/01 | 📝 Redação final do relatório, limpeza do repositório, publicação do dataset |
| **08/01** | 🏁 **Relatório e GitHub** |

No dia 19/12 precisa ter o assistente rodando, o estágio 1 fechado e algum número do estágio 2. O que for para a GPU tem que estar com o Renê uns dias antes.

---

## 👥 10. Equipe e papéis

| Integrante | Responsabilidade |
|---|---|
| **Alexandre Ferreira Ponte** | 🧭 Coordenação, desenho do benchmark e curadoria do Golden Dataset |
| **Elisangela Osório** | 🧹 Coleta, limpeza e chunking do corpus; 📏 avaliação (métricas e LLM-as-a-Judge) e análise de erros |
| **Renê Estevam Deckers** | 🔎 Pipeline de recuperação (indexação, busca híbrida, reranking), 🤖 geração com LLMs e 🖥️ execução dos experimentos na GPU |

> [!WARNING]
> O assistente de consulta ainda não tem responsável definido.

---

## 🚨 11. Riscos e como lidar

| Risco | Mitigação |
|---|---|
| 🎓 Sem validação externa | A validação por especialistas é extensão opcional; o gabarito parte dos enunciados do TCU e a equipe revisa todos os pares |
| 🖥️ Infraestrutura concentrada em uma única GPU | Execução em lote com salvamento parcial; modelos limitados a 24 GB; GPU em nuvem como contingência |
| 👩‍⚖️ Viés do LLM-juiz | Conferir manualmente uma amostra das notas; juiz diferente dos modelos avaliados |
| 🔒 LGPD e ética | Só decisões públicas; acórdãos sigilosos não estão na base aberta |
| ⏱️ Prazo curto até a apresentação | Priorizar o assistente e o estágio 1; reduzir o número de modelos antes de reduzir a qualidade do Golden Dataset |
| 🏋️ Carga concentrada em uma pessoa | Recuperação, geração e GPU estão com o Renê; redistribuir parte da geração ou do assistente |

---

## 🧭 12. Decisões em aberto

- [ ] **Divisão de papéis** — confirmação pelo grupo.
- [x] **Tecnologia do assistente** — React e FastAPI. Sem NestJS: o trabalho pesado já está em Python, e um segundo backend só repassaria a chamada.
- [ ] **Assistente** — quem implementa a tela e a API.
- [ ] **Qdrant ou FAISS**
  - **Proposta: Qdrant**, que filtra por metadados dentro da busca vetorial.
  - O FAISS exigiria filtrar depois da busca, o que pode devolver menos de K resultados.
  - O código já usa Qdrant.
- [ ] **LangChain ou LlamaIndex**
  - **Proposta: nenhum dos dois**, com código próprio sobre sentence-transformers, qdrant-client e RAGAS ([seção 8](#-8-o-que-a-literatura-muda-no-nosso-plano)).
- [ ] **Qwen3-Embedding** — incluir entre os embeddings do estágio 1 ([seção 8](#-8-o-que-a-literatura-muda-no-nosso-plano)).
- [ ] **Modelos e versões** — quais modelos abertos e proprietários. Os nomes em `configs/exemplo_estagio2.yaml` são marcadores.
- [ ] **Juiz** — qual modelo.
- [ ] **Especialistas** — se haverá validação externa (plus) e quem seriam.
- [ ] **Relatório** — formato: ensaio ou artigo.
- [ ] **Corte interno** — data para enviar experimentos à GPU antes de 19/12.
