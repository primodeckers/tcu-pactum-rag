# Referências da seção 2 (trabalhos relacionados)

Levantamento de 31/12/2026, feito por busca na web. **Nada abaixo foi aberto na fonte**: os dados vêm de resumos de busca. Antes de citar, abra o link e confira título, autores, ano e o número que entra no texto.

Legenda: **Sustenta** = a fonte diz o que o relatório afirma. **Ajustar** = a fonte existe, mas o texto do relatório precisa mudar. **Sem fonte** = não achei fonte que sustente a frase como está.

| # | Afirmação do relatório | Fonte encontrada | Situação |
|---|---|---|---|
| 1 | JurisTCU: 150 consultas sobre o TCU, mede a busca em enunciados | Fernandes, Ribeiro et al. **JurisTCU: A Brazilian Portuguese Information Retrieval Dataset with Query Relevance Judgments**. arXiv:2503.08379 (mar/2025; v2 em ago/2025). https://arxiv.org/abs/2503.08379 | Sustenta. Resumo: 16.045 documentos, 150 consultas, 15 documentos anotados por consulta, relevância por LLM com validação de especialistas. |
| 2 | Alucinação em RAG jurídico; premissa falsa aumenta o erro | Magesh, Surani, Dahl, Suzgun, Manning, Ho. **Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools**. *Journal of Empirical Legal Studies* 22 (2025), DOI 10.1111/jels.12413; arXiv:2405.20362. https://arxiv.org/abs/2405.20362 | Sustenta a primeira metade: as ferramentas da Lexis e da Thomson Reuters alucinam em mais de 17% das consultas. **Não confirmei o efeito da premissa falsa**; leia o artigo antes de afirmar isso, ou tire a frase. |
| 3 | Juiz LLM tende a confirmar o que o texto não diz; achar ausência de respaldo é mais difícil que achar contradição | Zheng et al. **Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena**. NeurIPS 2023, arXiv:2306.05685. https://arxiv.org/abs/2306.05685. Complemento: Tamber et al. **Benchmarking LLM Faithfulness in RAG with Evolving Leaderboards**. EMNLP 2025 (Industry), arXiv:2505.04847. https://arxiv.org/abs/2505.04847 | **Ajustar.** Zheng trata de vieses do juiz (posição, verbosidade, autopreferência), o que sustenta a ressalva da seção 8. Tamber mostra que detectar alucinação em RAG com juiz LLM segue difícil. **Nenhuma das duas compara "sem respaldo" com "contradição"**; essa frase ficou sem fonte. |
| 4 | Reranqueamento é o passo que mais melhora a recuperação | Nenhuma fonte única. Achados mistos: o reranqueador com cross-encoder **piorou** a busca no CLERC (Hou et al., arXiv:2406.17186); no LRAGE subiu uma tarefa 22,5 pontos e derrubou outra 10. | **Sem fonte, e a literatura é mista.** Troque pela nossa medida (se a tivermos na matriz de busca) ou reescreva: "o ganho do reranqueamento depende do corpus e do modelo; em textos jurídicos longos já foi negativo". |
| 5 | Chunking sofisticado não ganha de forma estável do corte simples | Qu, Tu, Bao. **Is Semantic Chunking Worth the Computational Cost?** Findings of NAACL 2025, arXiv:2410.13070. https://arxiv.org/abs/2410.13070 | Sustenta: o custo do chunking semântico não se justifica por ganhos consistentes. |
| 6 | O ranking multilíngue de embeddings não prevê o desempenho em português | MTEB-BR: **A Text Embedding Benchmark for Brazilian Portuguese**. arXiv:2607.04581 (jul/2026). https://arxiv.org/abs/2607.04581. Relacionado: **Beyond Multilingual Averages: MTEB-PT**, arXiv:2607.04071. | **Ajustar.** O resumo diz que a correlação entre o ranking multilíngue e o português é **moderada** (Spearman 0,75, n = 55, IC 95% de 0,54 a 0,89), com a maior divergência na recuperação. "Não prevê" é forte demais; escreva "prevê só de forma moderada". Os dois trabalhos têm nomes parecidos, confira qual é qual. |
| 7 | RAGAS: fidelidade e correção factual por frase | Es, James, Espinosa-Anke, Schockaert. **RAGAS: Automated Evaluation of Retrieval Augmented Generation**. EACL 2024 (demonstrações), arXiv:2309.15217. https://arxiv.org/abs/2309.15217 | Sustenta como referência da ferramenta. A **correção factual** (`factual_correctness`) vem da biblioteca, não do artigo de 2023; cite a versão usada (ragas 0.4.4). |

## Fontes do próprio projeto (não precisam de conferência externa)

- BGE-M3 (embeddings) e `bge-reranker-v2-m3`: confira o artigo e o cartão do modelo que vamos citar na seção 5. Eu não busquei.
- Os números da nossa avaliação vêm dos arquivos em `data/avaliacao/`.

## O que fazer

1. Abra os links 1, 2, 5, 6 e 7 e confira autores, ano e o número usado. Todos existem segundo a busca.
2. Resolva os itens 3 e 4 (sem fonte como estão): reescreva a frase ou retire.
3. No item 2, confirme no artigo o efeito da premissa falsa, ou tire essa parte.
4. Depois de conferir, me diga e eu troco o marcador [CONFERIR] da seção 2 por uma lista com as referências completas.
