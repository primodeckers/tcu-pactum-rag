---
name: TCU-Pactum
description: Manual de fichário aberto — consulta de jurisprudência com resposta em mancha de pergaminho ligada por fios aos trechos.
colors:
  pagina: "#f6f4e8"
  mesa: "#fbfaf3"
  tinta: "#13120f"
  tinta-suave: "#4f4d47"
  contorno: "#2a2824"
  contorno-claro: "#6d6c62"
  cromo: "#f8c833"
  oxido: "#ee6825"
  grama: "#559449"
  marca-texto: "#f8dc6b"
  errata: "#a3281d"
  pergunta-fundo: "#f8f7ea"
  consultar-borda: "#a88b2d"
  consultar-hover: "#f5bd1c"
  consultar-desabilitado: "#f1dc95"
  leitura-pergaminho: "#2a2118"
  titulo-pergaminho: "#1c1610"
typography:
  display:
    fontFamily: "Mohave, Sofia Sans Extra Condensed, Arial Narrow, sans-serif"
    fontSize: "42px"
    fontWeight: 700
    lineHeight: "48px"
    letterSpacing: "0.02em"
  headline:
    fontFamily: "Song Myung, Inria Serif, Georgia, serif"
    fontSize: "44px"
    fontWeight: 400
    lineHeight: "46px"
    letterSpacing: "0.02em"
  title:
    fontFamily: "Sofia Sans Condensed, Arial Narrow, sans-serif"
    fontSize: "19px"
    fontWeight: 700
    letterSpacing: "0.04em"
  body:
    fontFamily: "Prociono, Inria Serif, Georgia, serif"
    fontSize: "19px"
    fontWeight: 400
    lineHeight: "28px"
    letterSpacing: "-0.01em"
  body-ui:
    fontFamily: "Sofia Sans, Segoe UI, sans-serif"
    fontSize: "17.5px"
    fontWeight: 700
    lineHeight: "23px"
    letterSpacing: "-0.015em"
  label:
    fontFamily: "Sofia Sans Condensed, Arial Narrow, sans-serif"
    fontSize: "14.5px"
    fontWeight: 600
    letterSpacing: "0.12em"
  mono:
    fontFamily: "Martian Mono, Consolas, monospace"
    fontSize: "15.5px"
    fontWeight: 400
    lineHeight: "26px"
    letterSpacing: "0.01em"
rounded:
  xs: "2px"
  sm: "3px"
  tab: "10px"
  sheet: "16px"
  pill: "50%"
spacing:
  u: "1px"
  gap-filtros: "18px"
  gap-trechos: "12px"
  popover: "16px"
  mobile-gutter: "16px"
components:
  button-consultar:
    backgroundColor: "{colors.cromo}"
    textColor: "{colors.tinta}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "0 0"
    height: "36px"
    width: "148px"
  button-consultar-hover:
    backgroundColor: "{colors.consultar-hover}"
    textColor: "{colors.tinta}"
  button-consultar-disabled:
    backgroundColor: "{colors.consultar-desabilitado}"
    textColor: "{colors.tinta}"
  button-filtro:
    backgroundColor: "transparent"
    textColor: "{colors.tinta}"
    typography: "{typography.label}"
    rounded: "{rounded.xs}"
    padding: "4px 6px"
  input-pergunta:
    backgroundColor: "{colors.pergunta-fundo}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.sm}"
    height: "56px"
  card-trecho:
    backgroundColor: "{colors.pagina}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.sm}"
    padding: "21px 32px 1px 72px"
  aba-lei-8666:
    backgroundColor: "{colors.oxido}"
    textColor: "{colors.tinta}"
    typography: "{typography.title}"
    rounded: "{rounded.tab}"
  aba-lei-14133:
    backgroundColor: "{colors.grama}"
    textColor: "{colors.tinta}"
    typography: "{typography.title}"
    rounded: "{rounded.tab}"
  aba-lei-todas:
    backgroundColor: "{colors.cromo}"
    textColor: "{colors.tinta}"
    typography: "{typography.title}"
    rounded: "{rounded.tab}"
  errata-strip:
    backgroundColor: "#fffdf6"
    textColor: "{colors.tinta}"
    typography: "{typography.label}"
    padding: "10px 14px"
---

# Design System: TCU-Pactum

## Overview

**Creative North Star: "Manual de fichário com mancha de pergaminho"**

A interface é um manual de software aberto numa seção: mesa clara, folha de divisória com furos de fichário, abas de lei na borda e uma resposta que mancha o papel como pergaminho suave (textura `pergaminho-suave.png`, multiply + máscara radial) — não um adesivo flutuante nem bolha de chat. A direção original falava em placa de acetato; o artefato que embarca troca a placa por essa mancha de pergaminho e mantém o fichário, os fios de remissão e as abas.

Densidade de trabalho de desktop (quadro lógico 1280×720, unidade `--u`): rótulos em caixa alta condensada, leitura serifada na folha da resposta, ficha monoespaçada nos títulos de acórdão. Profundidade vem de papel, filetes, furos escavados e fios coloridos — não de cartões flutuantes genéricos. Em viewports estreitas (≤820px) a folha vira coluna, os fios somem e as abas viram faixa horizontal.

**Key Characteristics:**
- Mesa e página de cartão (`--mesa` / `--pagina`) como chão material, não fundo flat de app.
- Resposta como mancha de pergaminho com blend multiply e borda que some no papel.
- Abas de lei em óxido / grama / cromo na borda direita; fios de remissão ligam afirmações aos trechos.
- Tipografia em seis famílias com papéis fixos (marca, rótulo, UI, título, leitura, ficha).
- Escala espacial do comp: `N * var(--u)` com `--u = min(100cqw/1280, 1.25px)`.

## Colors

Paleta de papel envelhecido e tinta de escritório, com três acentos de aba/ação e um vermelho de errata.

### Primary
- **Cromo** (`#f8c833`): botão CONSULTAR, aba TODAS, filete padrão das divisórias, anel de foco da pergunta, destaque hover de filtros/sugestões. É a voz de ação — rara o bastante para saltar no papel.

### Secondary
- **Óxido** (`#ee6825`): aba LEI 8.666 e faixa de apoio das abas.
- **Grama** (`#559449`): aba LEI 14.133 e filete da divisória de lei.

### Tertiary
- **Marca-texto** (`#f8dc6b`): destaque linear em `mark` dentro do texto do trecho.
- **Errata** (`#a3281d`): citação sem fonte (sublinhado ondulado), título ERRATA, corpo de erro.

### Neutral
- **Página** (`#f6f4e8`): folha de divisória e fundo dos cartões de trecho.
- **Mesa** (`#fbfaf3`): superfície sob o quadro; também fundo de selects nas divisórias.
- **Pergunta-fundo** (`#f8f7ea`): caixa da pergunta.
- **Tinta** (`#13120f`): texto principal e contornos de foco.
- **Tinta-suave** (`#4f4d47`): lombada, placeholders, notas, estado vazio.
- **Contorno** (`#2a2824`) / **Contorno-claro** (`#6d6c62`): traços de papel e bordas de trecho.
- **Leitura-pergaminho** (`#2a2118`) / **Título-pergaminho** (`#1c1610`): tinta especificamente sobre a mancha de pergaminho.

### Named Rules
**The One Accent Rule.** Cromo (`#f8c833`) é a única cor de ação primária na folha; óxido e grama ficam nas abas de lei, não em botões genéricos.

**The Remission Palette Rule.** Cada trecho/afirmação/fio usa uma cor da sequência de remissão (`#7f1410`, `#0c1d5c`, `#1f4521`, `#8a3d08`, `#46297a`, `#0b5258`, `#5e3714`, `#6e1546`, `#3a4710`, `#1b3f60`), ciclada por índice — não reutilizar cromo/óxido/grama para esses vínculos.

## Typography

**Display Font:** Mohave (fallback Sofia Sans Extra Condensed / Arial Narrow)
**Body Font:** Prociono para leitura na folha; Sofia Sans para UI e afirmações
**Label/Mono Font:** Sofia Sans Condensed (rótulos); Martian Mono (ficha de acórdão)

**Character:** grotesca condensada em caixa alta para o aparato do manual; serifa Song Myung no título RESPOSTA; serifa Prociono no corpo da folha; mono Martian Mono nos identificadores de acórdão — seis papéis, sem misturar.

### Hierarchy
- **Display** (700, 42u / line 48u, tracking 0.02em): marca `TCU-PACTUM` no cabeçalho.
- **Headline** (400, 44u / line 46u): título `RESPOSTA` sobre o pergaminho (Song Myung).
- **Title** (700, ~19u, tracking 0.04em): rótulos verticais das abas; títulos de divisória em 13px / 0.14em.
- **Body** (400, 19u / 28u, tracking −0.01em): corpo de resposta (Prociono); trecho expandido em Sofia Sans 18.5u / 26u.
- **Body-UI** (700, 17.5u / 23u): afirmações clicáveis na folha (Sofia Sans).
- **Label** (600, 14.5u, tracking 0.10–0.16em, caixa alta): filtros, aviso, métricas, CONSULTAR, lombada.
- **Mono** (400, 15.5u / 26u): título do acórdão no cartão de trecho.

### Named Rules
**The Six Voices Rule.** Cada família tem um papel fixo: Mohave = marca; Condensed = rótulos; Sofia Sans = UI/afirmação; Song Myung = título RESPOSTA; Prociono = leitura na folha; Martian Mono = ficha. Não promover Prociono a UI nem Mohave a corpo.

## Layout

Quadro absoluto ancorado no comp 1280×720: `--u: min(100cqw / 1280, 1.25px)`, largura `1280u`, altura `720u`. A folha de divisória ocupa quase toda a mesa com furos à esquerda (18u) e abas à direita (~1229u). Cabeçalho fino (marca + filtros + aviso); pergunta larga (~81u, 1107×56u); resposta/pergaminho à esquerda (~64u, 525×500u); pilha de trechos à direita (~586u, 612×488u); métricas centradas no rodapé (~686u).

Ritmo interno: gaps de filtros 18u; lista de trechos 12u; padding de trecho com margem esquerda generosa (72u) para o ponto de remissão. Em ≤820px: coluna com gutter 16–18px, ordem abas → resposta → trechos → métricas; `--fios: nao`; folha e SVG de fios ocultos.

### Named Rules
**The Comp Unit Rule.** Medidas de desktop são `N * var(--u)` derivadas do quadro 1280×720; não introduzir espaçamento Tailwind ad hoc no quadro principal.

## Elevation & Depth

Híbrido material: a página é plana; profundidade vem de papel (sombra lateral da folha), furos com sombra interna, abas com sombra lateral curta, mancha de pergaminho em multiply + máscara radial, e elevação pontual no trecho ativo / tira de errata. Não há sistema de elevação Material.

### Shadow Vocabulary
- **Folha** (`2u 0 4u rgb(40 36 30 / 0.12)`): borda direita da divisória.
- **Furo** (inset escuro + anel suave): escavação dos furos do fichário.
- **Divisória** (`inset 0 6px 0 filete` + `0 6px 18px rgb(40 36 30 / 0.18)`): popover de filtro.
- **Trecho ativo** (`0 6u 16u` misturado com `--cor` a 22%): elevação ao acender o fio.
- **Errata** (`0 3u 10u rgb(40 36 30 / 0.18)` + rotação −0.8deg): bilhete solto sobre o papel.
- **Aba** (`3u 0 2u rgb(40 20 5 / 0.3)`): saliência das abas na borda.

### Named Rules
**The Stain Not Sticker Rule.** A textura de resposta usa `mix-blend-mode: multiply`, opacidade ~0.88 e máscara radial elíptica para sumir na página — nunca caixa opaca, cantos levantados de adesivo ou sombra de card flutuante sob a mancha.

## Shapes

Cantos quase retos no aparato de papel (2–3u em pergunta, botão, trecho, filtros). Abas usam raio só no lado externo (10–12u). Furos e pontos de remissão são círculos plenos. A folha tem canto superior direito a 16u. Sugestões são linhas de tinta com `border-radius: 0` e filete inferior — sem cartão.

### Named Rules
**The Paper Edge Rule.** Bordas de trabalho são `1.5u` (ou 1.5px nas divisórias) em contorno/contorno-claro; não usar hairlines de 1px genéricas nem raios grandes de “card UI”.

## Components

### Buttons
- **Shape:** quase retangular (3u); CONSULTAR com borda `#a88b2d`.
- **Primary (CONSULTAR):** fundo cromo, rótulo condensado tracking 0.08em, seta →; hover `#f5bd1c`; active `translateY(1u)`; disabled `#f1dc95` + `cursor: progress`.
- **Filtros:** ghost no desktop; hover/foco com lavagem cromo a 35%; em mobile ganham borda contorno-claro.
- **Sugestões:** linhas transparentes com filete inferior; hover lavagem cromo — não chips.

### Cards / Containers
- **Trecho:** fundo página, borda contorno-claro 1.5u, raio 3u; ponto oco colorido à esquerda; título Martian Mono; meta Sofia Sans; texto clamp 3 linhas até abrir.
- **Folha:** página + sombra lateral + linha de rodapé; furos com gradiente radial.
- **Divisória (popover):** página, filete inset cromo (grama na de lei), sombra ambiente.

### Inputs / Fields
- **Pergunta:** caixa 56u, fundo `#f8f7ea`, borda contorno 1.5u, raio 3u; texto Sofia Sans 600 / 20u; focus-within anel cromo 3u a 55% opacidade.
- **Selects/checkbox nas divisórias:** mesa, borda contorno-claro, raio 2px; accent-color contorno.

### Navigation
- **Abas de lei:** óxido / grama / cromo, texto vertical condensado; pressed com filete interno escuro e peso 800; hover brightness/saturate leve. Mobile: faixa superior com raio 10px no topo.
- **Filtros + aviso:** mesma voz de rótulo; aviso é disclaimer de produto em caixa alta, alinhado à direita no desktop.

### Signature: Folha de resposta (pergaminho)
- Classe legada `.acetato` / `.acetato-folha`; asset `/plates/pergaminho-suave.png`.
- Mancha multiply + máscara; texto `#2a2118` sobre a mancha; título Song Myung; afirmações com `--cor` de remissão; ERRATA levemente rotacionada quando há citação fora do contexto.

### Signature: Fios de remissão
- SVG absoluto; traço ~1.6u (2.6u quando aceso); não-ativos a 25% opacidade; desenho animado `desenhar` 520ms após a entrada dos trechos. Ausentes no breakpoint estreito.

### Seletor de modelo (divisória)
- Mesmo aparato de filtro (popover `divisoria-modelo`): opções só com rótulo curto (Qwen, Gemma 2, Sabiá 4, GPT 5.2) — sem nome de provedor no rótulo. Sem Gemma 3; Opus fora do seletor (só juiz).
- O rodapé de métricas ecoa o **provedor·modelo efetivos** e, com o **stream SSE**, atualiza **tokens e tempos ao vivo** (`progresso`) até o `final`.
- Durante a consulta: spinner no CONSULTAR (óxido, giro lento; timeout **180s**, reseta em erro); skeleton no painel de trechos **até** o primeiro token; aí trechos e texto da resposta pintam juntos (sincronização API + buffer na UI).

### Estado da UI (14/12/2026)
- Mancha de pergaminho + fios + abas de lei embarcados; markdown (negrito/itálico) na resposta.
- Corpus demo: 4.903 acórdãos (BGE); seletor alinhado a `configs/exemplo_estagio2.yaml` (`qwen3:14b`, `gemma2:9b`, …).
- Streaming ponta a ponta; trechos e tokens sincronizados no primeiro pedaço.
- Curadoria Golden: resultados do piloto em `data/golden/`. **`/dashboard`** separa a origem: fidelidade e correção factual vêm do RAGAS (série dos 153 já medida); Recall, citação, abstenção, latência e custo são código do projeto. A tabela RAGAS tem duas colunas com cabeçalho: Fidelidade (fração das frases da resposta que o juiz achou no enunciado) e Correção factual (também cobra o pedaço omitido). A régua de cada frase é 0 ou 1. Outra tabela mostra a nota 0 a 10 do juiz nas respostas de cinco geradores (Sabiá, GPT, Gemma 3 12B, Qwen e Gemma 2) nos 10 pares do Golden (não são 30 pares: são 10, vezes cinco modelos). O Gemma 2 aparece com o rótulo contexto truncado: janela de 8.192 tokens, entrada de cerca de 4 mil, fidelidade 0,647 e correção 0,311, não comparável com Sabiá (0,968 e 0,404), GPT (0,989 e 0,516), Gemma 3 (0,939 e 0,309) e Qwen (0,932 e 0,266), que viram os 30 chunks. Custo da série: US$ 9,44 na primeira rodada e US$ 4,07 na refeita. Não é curadoria item a item. UI de revisão humana na tela **ainda não**.
- Direção: este arquivo + `.impeccable/design.json`. Marcos: demo RAG **19/12**; Golden ~100 **08/01**.

## Do's and Don'ts

### Do:
- **Do** tratar a resposta como mancha de pergaminho no papel da divisória (multiply + máscara), ligada por fios aos trechos.
- **Do** medir o quadro desktop em unidades do comp (`N * var(--u)`).
- **Do** usar cromo só para ação primária e aba TODAS; óxido/grama para as abas de lei nomeadas.
- **Do** marcar citação fora do contexto com errata vermelha (ondulado + tira ERRATA), nunca esconder.
- **Do** manter o aviso `NÃO É SERVIÇO OFICIAL DO TCU` em voz de rótulo — é compromisso de produto, não ornamentação.

### Don't:
- **Don't** reintroduzir placa de acetato opaca, canto levantado de adesivo ou card flutuante no lugar da mancha de pergaminho.
- **Don't** usar bolha de chat, painel lateral genérico de “sources” ou cartões com sombra multicamada sob a resposta.
- **Don't** misturar as seis famílias tipográficas fora dos papéis definidos.
- **Don't** pintar fios/afirmações com cromo, óxido ou grama — use a sequência de remissão.
- **Don't** inventar abas “ultramar” ou outros acentos de worldboard que não embarcaram; as abas que existem são óxido, grama e cromo.
