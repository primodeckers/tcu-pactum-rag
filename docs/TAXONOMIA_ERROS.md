# Taxonomia de erros nas respostas dos geradores

Rascunho de 28/12/2026, para a seção 8 do relatório. Base: as **204 respostas** dos quatro geradores nos **51 pares ouro** do `golden_v0` (busca de produção, 30 chunks, Qwen 3 14B e Gemma 3 12B com `num_ctx` 32768). Juiz das notas: `gpt-6.3-astra`.

> [!WARNING]
> **Quem classificou:** uma só pessoa (Claude Code), lendo o motivo que o juiz deu para cada nota baixa e conferindo as citações por código. Não li de novo os acórdãos inteiros, e o juiz é o mesmo que deu as notas. As contagens servem de **mapa dos erros**, não de medida. Antes de entrar no relatório, um humano precisa conferir uma amostra (sugestão: 15 respostas).

## Como foi feito

| Parte | Como | Onde |
|---|---|---|
| **Citações** | Código. Extrai os acórdãos citados e confere com o corpus e com os 30 trechos recuperados. Roda nas 204 respostas. | `scripts/classificar_erros.py` → `data/avaliacao/taxonomia_auto_golden_v0_ouro.jsonl` |
| **Erros de conteúdo** | À mão, só nas respostas com **nota até 5** (61 de 204; 55 depois de tirar os `sem_respaldo`). Uma categoria principal e até duas secundárias. | `data/avaliacao/taxonomia_manual_golden_v0_ouro.jsonl` |

Ficaram **fora das contas** os pares `sem_respaldo` (6 respostas com nota baixa), porque o gabarito deles está em revisão. Respostas com nota 6 ou mais não foram classificadas, então erros leves nelas não aparecem.

## As categorias

### De conteúdo (à mão)

| Cód. | Categoria | O que é | Exemplo real |
|---|---|---|---|
| **M1** | Atribuição indevida | Atribui a um acórdão uma tese que o trecho dele não sustenta. | `multi_hop-003`, Sabiá: o trecho do Acórdão 878/2026 só relata a decisão recorrida, e a resposta o usa como fundamento do Tribunal. |
| **M2** | Omissão do gabarito | Resposta incompleta: deixa de fora o acórdão ou a tese central. | `multi_hop-004`, Gemma 3: omite a distinção entre CAT em nome da empresa e dos profissionais. |
| **M3** | Inversão da tese | Diz o contrário do que o acórdão decidiu. | `multi_hop-002`, Qwen: admite recibos, e o Acórdão 519/2025 diz que recibos isolados não bastam. |
| **M4** | Generalização | Trata a posição de um acórdão, de um relator ou de um caso como entendimento consolidado. | `evolucao-018`, Sabiá: confunde a posição do relator no Acórdão 1778/2026 com entendimento do Tribunal. |
| **M5** | Regime ou vigência | Mistura regimes legais, ou apresenta como vigente o que é de outro regime. | `multi_hop-038`, Qwen: afirma a possibilidade pelo Decreto 7.892/2013 e mistura a Lei 13.303 com o art. 85 da Lei 14.133. |
| **M6** | Confusão de conceitos | Troca duas coisas parecidas. | `multi_hop-004`, Qwen: confunde CAT (em nome dos profissionais) com CAO (em nome da empresa). |
| **M7** | Abstenção indevida | Se abstém, mas os trechos respondem. | `multi_hop-020`, Gemma 3: abstenção, e o Acórdão 1678/2021 (itens 14 a 16) responde. |
| **M8** | Não se absteve | Responde quando o gabarito pede abstenção. Só nos `sem_respaldo`, **em revisão**, por isso não entra nas contas. | `sem_respaldo-007`, Qwen. |

### De citação (por código)

| Cód. | Categoria | O que é |
|---|---|---|
| **A1** | Citação sem origem | Cita acórdão que não está no corpus **nem** aparece escrito nos 30 trechos. É a candidata a invenção. |
| **A2** | Citação de segunda mão | Cita acórdão que não está no corpus, mas que um trecho menciona (um Voto cita um precedente antigo). O número existe; o modelo não leu o texto dele. |
| **A3** | Real, fora dos 30 trechos | Cita acórdão do corpus que a busca não trouxe. |
| **A4** | Sem colegiado | Cita só "Acórdão 1234/2021". A numeração recomeça por colegiado, então a citação é ambígua. |

## O que apareceu

### Respostas com nota até 5, sem os `sem_respaldo`

| | Gemma 3 12B | GPT 5.2 | Qwen 3 14B | Sabiá 4 |
|---|:---:|:---:|:---:|:---:|
| Respostas com nota ≤ 5 (de 51) | 25 | 5 | 18 | 7 |

Categoria principal (e, entre parênteses, em quantas respostas ela aparece, principal ou secundária):

| Cód. | Categoria | Gemma 3 | GPT 5.2 | Qwen 3 | Sabiá 4 | Total |
|---|---|:---:|:---:|:---:|:---:|:---:|
| M1 | Atribuição indevida | 8 (18) | 5 (5) | 8 (13) | 3 (3) | **24** |
| M3 | Inversão da tese | 4 (5) | 0 | 5 (6) | 0 | 9 |
| M4 | Generalização | 2 (4) | 0 (2) | 1 (2) | 2 (4) | 5 |
| M5 | Regime ou vigência | 2 (3) | 0 | 2 (2) | 1 (1) | 5 |
| M6 | Confusão de conceitos | 2 (4) | 0 | 2 (2) | 1 (1) | 5 |
| M2 | Omissão do gabarito | 4 (16) | 0 (1) | 0 (9) | 0 (4) | 4 |
| M7 | Abstenção indevida | 3 | 0 | 0 | 0 | 3 |

### Citações, nas 204 respostas

| | Gemma 3 | GPT 5.2 | Qwen 3 | Sabiá 4 |
|---|:---:|:---:|:---:|:---:|
| Respostas com alguma citação | 44 | 44 | 47 | 48 |
| A1 sem origem | **3** | 0 | 0 | 0 |
| A2 de segunda mão | 7 | 4 | 11 | 7 |
| A3 real, fora dos 30 trechos | 2 | 1 | 2 | 3 |
| A4 sem colegiado | 6 | 0 | 0 | 2 |
| Deixou de citar algum acórdão do gabarito | 32 | 24 | 32 | 22 |

### Leituras

1. **O erro dominante é a atribuição indevida (M1)**, nos quatro modelos: 24 das 55 respostas ruins, e aparece em 39 se contarmos as secundárias. O modelo acha o acórdão certo, ou um acórdão próximo, e põe na boca dele uma tese que o trecho não traz. Isso casa com o que a nota 0 a 10 mede e mostra que citar o acórdão **não prova** que a afirmação está nele.
2. **A inversão da tese (M3) é quase só dos modelos locais** (9 de 9, Gemma 3 e Qwen). É o erro mais perigoso para quem consulta: a resposta diz o contrário do Tribunal.
3. **O GPT quase não erra o conteúdo** (5 respostas ruins) e o Sabiá pouco (7). A diferença entre API e local aparece mais no volume de erros do que no tipo.
4. **Citação inventada de verdade (A1) é rara:** só 3 respostas, todas do Gemma 3 (`busca_direta-018`, `evolucao-027`, `multi_hop-033`). A maior parte das citações que "não existem no corpus" (A2) são precedentes antigos que um trecho menciona. Isso importa para a conta de "citação inexistente": o corpus é um recorte, e um acórdão de 2013 não estar nele não quer dizer que o modelo inventou.
5. **O Gemma 3 é o único que cita sem colegiado de forma repetida** (6 respostas), e seus erros se concentram em omitir e atribuir. Das 3 abstenções indevidas, as 3 são dele.
6. **Evolução e multi-hop têm mais respostas ruins que busca direta** (12 de 32 e 28 de 76 contra 13 de 64). A taxonomia não separa o motivo; vale juntar isso com o Recall por tipo.

## Limites

- **Um só classificador, e circular.** As categorias saíram do texto do juiz. Falta uma segunda leitura humana e, de preferência, uma rodada com outro juiz.
- **O juiz não foi conferido citação por citação.** Nos casos que olhei (`busca_direta-018`, GPT: Acórdão 2050/2014) o juiz tinha razão: o acórdão só é mencionado dentro de um trecho (A2). Mas a conferência foi por amostra, não de todas.
- **Só nota ≤ 5.** Erros em respostas com nota alta não foram contados.
- **n = 51 por modelo, uma rodada.** Diferenças pequenas (5 contra 7 respostas ruins) não são resultado.
- **Os `sem_respaldo` ficaram de fora** até a revisão do gabarito terminar.

## Achado paralelo: o extrator de citações não via negrito (corrigido em 28/12)

`extrair_citacoes` não reconhecia `Acórdão **547/2026-Plenário**` (negrito do markdown). O GPT escreve assim em 19 das 51 respostas, e essas citações eram ignoradas, o que subestimava a revocação dele.

**Correção:** o extrator agora tira `*` e `_` antes de procurar (`src/tcu_pactum/citacoes.py`, com teste novo). `scripts/recalcular_citacao.py` recalculou os quatro campos de citação (precisão, revocação, ambíguas, fora do contexto) nos arquivos de respostas, sem chamar modelo nem API, e `web/public/metricas.json` foi regenerado. A nota do juiz não mudou.

Nos 51 pares ouro (precisão / revocação):

| | Antes | Depois |
|---|:---:|:---:|
| GPT 5.2 | 0,53 / 0,46 | **0,50 / 0,66** |
| Qwen 3 14B | 0,45 / 0,52 | 0,44 / 0,52 |
| Sabiá 4, Gemma 3 12B | sem mudança | |

No piloto de 10 pares só o GPT mudou (0,60 / 0,50 → 0,55 / 0,55). Com isso o GPT empata com o Sabiá na revocação (0,66 e 0,70 em 28/12; 0,65 e 0,68 depois que os pares 005 e 014 passaram a ter gabarito, em 29/12), e a leitura "o Sabiá aponta mais acórdãos certos" deixou de valer.
