---
version: 1
slug: "web-src-app-tsx"
primary_target: "web/src/App.tsx"
related_targets: ["web/src/App.css"]
---

# Assistente de consulta (web/)

Escopo: tela única de consulta, modo Operate. Público: servidores que consultam jurisprudência no trabalho (pregoeiro, auditor, gestor); a banca vê funcionando na demonstração de 19/12.

Tarefa: fazer uma pergunta sobre licitações e contratos, ler a resposta e conferir cada afirmação no trecho do acórdão que a sustenta. Conteúdo: resposta, até 10 trechos (acórdão, colegiado, seção, data, relator), citações verificadas contra os trechos, filtros (período, colegiado, lei), tempos de busca e geração, tokens, aviso de que não é serviço oficial do TCU. Contrato da API: `POST /api/perguntar`, `GET /api/saude`.

Comp aprovado: `.impeccable/mocks/comp-b-acetato.jpg` (direção 0d6fbf55, desafiante "Manual com abas de acetato").

## Direction contract

THESIS: A resposta é uma folha de acetato posta sobre as fontes: o que ela afirma está ligado à frase que a sustenta, visível por baixo. Recusa a bolha de chat com fontes num painel lateral.

OWN-WORLD: Manual de software em caixa aberto numa seção: página de cartão de divisória, furos de fichário na margem, abas coloridas na borda direita (amarelo-cromo, laranja-óxido, grama, ultramar), tipo grotesco condensado em caixa alta para rótulos, serifa de leitura para a resposta, acetato leitoso com canto levantado, fios de remissão finos coloridos, botão amarelo-cromo com seta.

STORY: O servidor pergunta, vê a resposta sobre os trechos, segue o fio até a frase do acórdão, nota quando uma citação não tem fonte (tira de errata) e filtra por lei pela aba.

FIRST VIEWPORT: Cabeçalho fino com marca, filtros e aviso; barra de pergunta larga com CONSULTAR amarelo à direita; abaixo, acetato ocupando ~45% à esquerda sobre a pilha de trechos à direita, fios ligando marcadores [n] aos trechos; abas de lei na borda direita; linha de métricas no rodapé.

FORM: Desafiante "Manual com abas de acetato", adotado pelo usuário entre os recusados; seed 0d6fbf55. Interação-assinatura: ao passar ou focar um marcador [n], o fio acende e o trecho correspondente sobe e destaca a frase.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
