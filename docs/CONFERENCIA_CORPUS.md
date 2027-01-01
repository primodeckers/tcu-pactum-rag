# Conferência do corpus limpo (extração e recorte)

Amostra de 30 acórdãos (5 por ano, semente fixa). Para cada um, responda duas perguntas:

1. **Extração:** o texto extraído reproduz o HTML original sem perder trechos nem deixar lixo (tags, entidades, cabeçalhos repetidos, seção trocada)? Responda **ok**, **parcial** ou **erro**, e diga o que viu.
2. **Recorte:** o acórdão trata de licitação ou contrato administrativo? Responda **sim** ou **não** (ex.: aposentadoria, pensão e tomada de contas de convênio sem licitação são **não**).

Os sinais automáticos ajudam, mas não substituem a leitura: `razão` é o tamanho do texto extraído dividido pelo do HTML sem tags (perto de 1 é bom; abaixo de 0,85 merece olhar).

## C1. Acórdão 405/2021-Plenário (`ACORDAO-COMPLETO-2401449`)

**Tipo de processo:** TOMADA DE CONTAS ESPECIAL (TCE)  
**Assunto:** Recursos de reconsideração interpostos contra decisão em tomada de contas especial que julgou irregulares as contas dos recorrentes, bem como aplicou-lhes débito e multas em razão de irregularidades na execução de convênios para a implantação de sistema informatizado de tratamento de digitais.  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “LICITA”)  
**Sumário:** TOMADA DE CONTAS ESPECIAL AUTUADA POR FORÇA DO ACÓRDÃO 1.280/2011-TCU-2ª CÂMARA. IRREGULARIDADES NA EXECUÇÃO DE CONVÊNIOS PARA A IMPLANTAÇÃO DE SISTEMA INFORMATIZADO DE TRATAMENTO DE DIGITAIS (AFIS). FRAUDE AO PROCEDIMENTO LICITATÓRIO. CITAÇÕES E AUDIÊNCIAS. CONTAS IRREGULARES. DÉBITO. MULTA. DECLARAÇÃO DE INIDONEIDADE DA LICITANTE FRAUDADORA. RECURSOS DE RECONSIDERAÇÃO. CONHECIMENTOS. PROVIMENTO E REFORMA DO JULGADO PARA EXCLUIR A MULTA DE TRÊS RECORRENTES. NEGATIVA DE PROVIMENTO AOS DEMAIS REC [...]

**Sinais automáticos:** Relatório: 184476/184880 = 1.00; Voto: 12438/12444 = 1.00; Acórdão: 1670/1671 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Rel/Voto_-_1º_§"> Em julgamento recursos de reconsideração interpostos por Almir Silva Paixão, Ivan Gibim Lacerda, Fundação Ezute (antiga Fundação Atech), Fundação Cândido Rondon, Mirgon Eberhardt, Pedro Alberto da Silva Alvarenga, Emi Kiuchi, José Dirceu Galão e João Batista Mendes (peças 367, 368, 466-467, 469, 392, 400, 396, 418 e 398, respectivamente), contra o <acordao_decisao_tcu colegiado="Plenário" numero="2293" ano="2017" >Acórdão 2.293/2017-TCU-Plenário</acordao_decisao [...]
```

**Texto extraído (início do Voto):**

> Em julgamento recursos de reconsideração interpostos por Almir Silva Paixão, Ivan Gibim Lacerda, Fundação Ezute (antiga Fundação Atech), Fundação Cândido Rondon, Mirgon Eberhardt, Pedro Alberto da Silva Alvarenga, Emi Kiuchi, José Dirceu Galão e João Batista Mendes (peças 367, 368, 466-467, 469, 392, 400, 396, 418 e 398, respectivamente), contra o Acórdão 2.293/2017-TCU-Plenário. O presente feito trata originalmente de tomada de contas especial decorrente de representação do Ministério Público d [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C2. Acórdão 80/2025-Plenário (`ACORDAO-COMPLETO-2690443`)

**Tipo de processo:** REPRESENTAÇÃO (REPR)  
**Assunto:** Referendo de medida cautelar em representação a respeito de possíveis irregularidades em pregão para contratação de serviços de jardinagem e paisagismo.  
**Entrou no recorte por:** regime 14.133  
**Sumário:** REPRESENTAÇÃO. MEDIDA CAUTELAR. REFERENDO.

**Sinais automáticos:** Relatório: 35681/35697 = 1.00; Voto: 3179/3179 = 1.00; Acórdão: 796/796 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="#Normal">Em exame, representação formulada pela empresa Sulclean Serviços Ltda., com pedido de suspensão cautelar da licitação, a respeito de possíveis irregularidades ocorridas na condução de pregão eletrônico[footnoteRef:1] promovido pela Universidade Federal de Santa Maria, tendo por objeto a "contratação de serviço de corte e roçada de vegetação rasteira, principalmente grama e capim, quantificado sob demanda, por m², com acabamento na base de plantas e árvores, arbustos, meios-fio [...]
```

**Texto extraído (início do Voto):**

> Em exame, representação formulada pela empresa Sulclean Serviços Ltda., com pedido de suspensão cautelar da licitação, a respeito de possíveis irregularidades ocorridas na condução de pregão eletrônico[footnoteRef:1] promovido pela Universidade Federal de Santa Maria, tendo por objeto a "contratação de serviço de corte e roçada de vegetação rasteira, principalmente grama e capim, quantificado sob demanda, por m², com acabamento na base de plantas e árvores, arbustos, meios-fios, cercas, calçadas [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C3. Acórdão 1576/2022-Plenário (`ACORDAO-COMPLETO-2540578`)

**Tipo de processo:** RELATÓRIO DE AUDITORIA (RA)  
**Assunto:** Pedido de reexame em face de acórdão que aplicou multa ao recorrente, em virtude de irregularidades na execução de contrato cujo objeto é obra de canalização e dragagem do Rio Bengalas, situada em Nova Friburgo/RJ.  
**Entrou no recorte por:** regime 8.666  
**Sumário:** PEDIDO DE REEXAME EM RELATÓRIO DE AUDITORIA. FISCOBRAS/2015. OBRAS DE CANALIZAÇÃO E DRAGAGEM DO RIO BENGALAS, EM NOVA FRIBURGO/RJ. ALTERAÇÃO DO OBJETO LICITADO. EXTRAPOLAÇÃO DOS LIMITES LEGAIS DE ADITAMENTO CONTRATUAL. AUDIÊNCIAS, DETERMINAÇÕES E OITIVAS. REJEIÇÃO DAS RAZÕES DE JUSTIFICATIVA. MULTA. CONHECIMENTO DO RECURSO. ARGUMENTOS RECURSAIS INCAPAZES DE ALTERAR A DELIBERAÇÃO RECORRIDA. NEGATIVA DE PROVIMENTO.

**Sinais automáticos:** Relatório: 39254/39258 = 1.00; Voto: 15358/15363 = 1.00; Acórdão: 771/772 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p>Em apreciação pedido de reexame interposto por João Carlos Grilo Carletti contra multa imposta por meio do <acordao_decisao_tcu colegiado="Plenário" numero="2150" ano="2021" >Acórdão 2.150/2021-TCU-Plenário</acordao_decisao_tcu>, de relatoria do Ministro Benjamin Zymler. </p><p> Estes autos têm origem em auditoria realizada pela Secretaria de Infraestrutura Urbana - SeinfraUrbana, no âmbito do Fiscobras/2015, cujo escopo foi a verificação da conformidade da gestão dos recursos financeiros tra [...]
```

**Texto extraído (início do Voto):**

> Em apreciação pedido de reexame interposto por João Carlos Grilo Carletti contra multa imposta por meio do Acórdão 2.150/2021-TCU-Plenário, de relatoria do Ministro Benjamin Zymler. Estes autos têm origem em auditoria realizada pela Secretaria de Infraestrutura Urbana - SeinfraUrbana, no âmbito do Fiscobras/2015, cujo escopo foi a verificação da conformidade da gestão dos recursos financeiros transferidos por força do Termo de Compromisso 0367.938-83/2011 (Siafi 671373), destinado a executar as [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C4. Acórdão 2115/2024-Plenário (`ACORDAO-COMPLETO-2674593`)

**Tipo de processo:** REPRESENTAÇÃO (REPR)  
**Assunto:** Representação acerca de possíveis irregularidades ocorridas em concorrência que teve por objeto a contratação de empresa especializada na prestação de serviços de engenharia para execução da obra de construção de uma unidade operacional de tipologia DN em Ji Paraná/RO.  
**Entrou no recorte por:** regime 8.666  
**Sumário:** REPRESENTAÇÃO. SEST/SENAT. LICITAÇÃO VOLTADA À CONTRATAÇÃO DE EMPRESA ESPECIALIZADA NA PRESTAÇÃO DE SERVIÇOS DE ENGENHARIA PARA EXECUÇÃO DA OBRA DE CONSTRUÇÃO DE UMA UNIDADE OPERACIONAL EM JIPARANÁ/RO. POSSÍVEL AFRONTA AO REGULAMENTO DE LICITAÇÕES E CONTRATOS DO SEST/SENAT E AOS PRINCÍPIOS LICITATÓRIOS DA ISONOMIA, DA COMPETITIVIDADE, DA VINCULAÇÃO AO INSTRUMENTO CONVOCATÓRIO E DO JULGAMENTO OBJETIVO. PRESENÇA DO FUMUS BONI IURIS E DO PERICULUM IN MORA. DEFERIMENTO DE CAUTELAR SUSPENSIVA DO CERT [...]

**Sinais automáticos:** Relatório: 23571/23588 = 1.00; Voto: 2530/2530 = 1.00; Acórdão: 2703/2704 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p> Trata-se de Representação, com pedido de medida cautelar, formulada pela empresa Quântica Engenharia Ltda. (CNPJ 04.254.334/0001-42), com foco na Concorrência 21/2023 lançada pelos Conselhos Nacionais do Serviço Social do Transporte (Sest) e do Serviço Nacional de Aprendizagem do Transporte (Senat), com vistas à contratação de empresa especializada na prestação de serviços de engenharia para execução da obra de construção de uma unidade operacional em JiParaná/RO, no valor estimado de R$ 14. [...]
```

**Texto extraído (início do Voto):**

> Trata-se de Representação, com pedido de medida cautelar, formulada pela empresa Quântica Engenharia Ltda. (CNPJ 04.254.334/0001-42), com foco na Concorrência 21/2023 lançada pelos Conselhos Nacionais do Serviço Social do Transporte (Sest) e do Serviço Nacional de Aprendizagem do Transporte (Senat), com vistas à contratação de empresa especializada na prestação de serviços de engenharia para execução da obra de construção de uma unidade operacional em JiParaná/RO, no valor estimado de R$ 14.852. [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C5. Acórdão 1876/2026-Plenário (`ACORDAO-COMPLETO-2772784`)

**Tipo de processo:** DESESTATIZAÇÃO (DES)  
**Assunto:** Processo de desestatização em que se acompanha a concessão dos serviços de operação e manutenção do Projeto de Integração do Rio São Francisco com Bacias Hidrográficas do Nordeste Setentrional (Pisf).  
**Entrou no recorte por:** regime 14.133  
**Sumário:** DESESTATIZAÇÃO. PARCERIA PÚBLICO-PRIVADA. MODALIDADE CONCESSÃO ADMINISTRATIVA. OPERAÇÃO E MANUTENÇÃO DO PROJETO DE INTEGRAÇÃO DO RIO SÃO FRANCISCO COM BACIAS HIDROGRÁFICAS DO NORDESTE SETENTRIONAL (PISF). RITO DA IN-TCU 81/2018. AUSÊNCIA DE JUSTIFICATIVA TÉCNICA DOCUMENTADA PARA A OPÇÃO PELO MODELO DE PPP ADMINISTRATIVA. NECESSIDADE DE FORTALECIMENTO DA CAPACIDADE INSTITUCIONAL DO PODER CONCEDENTE. JUNTADA DE VERSÃO SUPERVENIENTE DA MINUTA CONTRATUAL. NECESSIDADE DE CONDICIONAR A REMUNERAÇÃO DA [...]

**Sinais automáticos:** Relatório: 417837/417905 = 1.00; Voto: 94387/94401 = 1.00; Acórdão: 12013/12013 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p> Cuidam os autos de acompanhamento de processo de desestatização, conduzido sob o rito da Instrução Normativa-TCU 81/2018 e referente à concessão dos serviços de operação e manutenção do Projeto de Integração do Rio São Francisco com Bacias Hidrográficas do Nordeste Setentrional (Pisf), estruturado como Parceria Público-Privada (PPP), na modalidade administrativa, com valor estimado de R$ 13,65 bilhões e prazo de 30 anos.</p><p class="list_Paragraph">O empreendimento se reveste de notória rel [...]
```

**Texto extraído (início do Voto):**

> Cuidam os autos de acompanhamento de processo de desestatização, conduzido sob o rito da Instrução Normativa-TCU 81/2018 e referente à concessão dos serviços de operação e manutenção do Projeto de Integração do Rio São Francisco com Bacias Hidrográficas do Nordeste Setentrional (Pisf), estruturado como Parceria Público-Privada (PPP), na modalidade administrativa, com valor estimado de R$ 13,65 bilhões e prazo de 30 anos. O empreendimento se reveste de notória relevância e materialidade porquanto [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C6. Acórdão 247/2022-Plenário (`ACORDAO-COMPLETO-2526139`)

**Tipo de processo:** SOLICITAÇÃO DO CONGRESSO NACIONAL (SCN)  
**Assunto:** Solicitação do Congresso Nacional em que se requer a realização de auditoria combinada (conformidade e operacional) nas operações de crédito realizadas com recursos dos Fundos Constitucionais de Financiamento.  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “licita”)  
**Sumário:** SOLICITAÇÃO DO CONGRESSO NACIONAL. AUDITORIA COMBINADA (CONFORMIDADE E OPERACIONAL) DAS OPERAÇÕES DE CRÉDITO COM RECURSOS DOS FUNDOS CONSTITUCIONAIS DE FINANCIAMENTO. CONHECIMENTO E AUTORIZAÇÃO PARA REALIZAÇÃO DA AUDITORIA.

**Sinais automáticos:** Relatório: 30465/30508 = 1.00; Voto: 7698/7705 = 1.00; Acórdão: 2047/2049 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe"> Atendidos os requisitos de admissibilidade, pode ser conhecida esta solicitação da Comissão de Fiscalização Financeira e Controle da Câmara dos Deputados - CFFC/CD, a partir da Proposta de Fiscalização e Controle - PFC 44/2019, de autoria do Deputado Federal José Nelto e relatada pelo Deputado Federal Hildo Rocha, para a realização de "<i>auditoria contábil e financeira, bem como verificação de adequação de legalidade e de legitimidade, das operações de crédito realiza [...]
```

**Texto extraído (início do Voto):**

> Atendidos os requisitos de admissibilidade, pode ser conhecida esta solicitação da Comissão de Fiscalização Financeira e Controle da Câmara dos Deputados - CFFC/CD, a partir da Proposta de Fiscalização e Controle - PFC 44/2019, de autoria do Deputado Federal José Nelto e relatada pelo Deputado Federal Hildo Rocha, para a realização de "auditoria contábil e financeira, bem como verificação de adequação de legalidade e de legitimidade, das operações de crédito realizadas com recursos dos Fundos Co [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C7. Acórdão 1705/2023-Plenário (`ACORDAO-COMPLETO-2492835`)

**Tipo de processo:** TOMADA DE CONTAS ESPECIAL (TCE)  
**Assunto:** Tomada de contas especial instaurada com a finalidade de apurar os indícios de irregularidade em contrato relativo à construção do Hospital da Base Aérea de Natal/RN. Analise das alegações de defesa e razões de justificativa.  
**Entrou no recorte por:** regime 8.666  
**Sumário:** TOMADA DE CONTAS ESPECIAL DECORRENTE DE AUDITORIA REALIZADA EM SEDE DE REPRESENTAÇÃO. CONSTRUÇÃO DO HOSPITAL DA BASE AÉREA DE NATAL/RN. DEFERIMENTO INDEVIDO DE PEDIDO DE REEQUILÍBRIO ECONÔMICO-FINANCEIRO. OBRA INICIADA SEM LICENÇA PRÉVIA AMBIENTAL. EXECUÇÃO DE SERVIÇOS COM QUALIDADE DEFICIENTE. NÃO COMPROVAÇÃO DA EXISTÊNCIA DE ESTUDO PRELIMINAR SOBRE A VIABILIDADE TÉCNICA, ECONÔMICA E AMBIENTAL DA OBRA. SUBCONTRATAÇÃO IRREGULAR. CITAÇÕES E AUDIÊNCIAS. CONTAS REGULARES DE VÁRIOS RESPONSÁVEIS. CON [...]

**Sinais automáticos:** Relatório: 147468/147507 = 1.00; Voto: 75124/75160 = 1.00; Acórdão: 4264/4267 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p> Em exame uma das quatro Tomadas de Contas Especiais instauradas por determinação contida no subitem 9.1 do <acordao_decisao_tcu colegiado="Plenário" numero="121" ano="2012" >Acórdão 121/2012-Plenário</acordao_decisao_tcu> (TC <processo_tcu numero="448820105" >004.488/2010-5</processo_tcu>), com a finalidade de apurar indícios de irregularidades em contratos celebrados entre unidades do Comando da Aeronáutica e a empresa Prescon Projetos Estruturais e Construções Ltda..</p><p>2. O exame da ma [...]
```

**Texto extraído (início do Voto):**

> Em exame uma das quatro Tomadas de Contas Especiais instauradas por determinação contida no subitem 9.1 do Acórdão 121/2012-Plenário (TC 004.488/2010-5), com a finalidade de apurar indícios de irregularidades em contratos celebrados entre unidades do Comando da Aeronáutica e a empresa Prescon Projetos Estruturais e Construções Ltda.. 2. O exame da matéria teve início no Relatório de Levantamento de Auditoria do programa de trabalho "Implantação do Centro Espacial de Alcântara/MA" (TC 006.286/200 [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C8. Acórdão 550/2026-Plenário (`ACORDAO-COMPLETO-2666388`)

**Tipo de processo:** TOMADA DE CONTAS ESPECIAL (TCE)  
**Assunto:** Embargos de declaração em face de acórdão proferido em tomada de contas especial instaurada em razão de irregularidades identificadas em licitações e contratos custeados com verbas oriundas de contrato de repasse firmado para construção de complexo hídrico e de convênio destinado à construção de 194 [...]  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “licita”)  
**Sumário:** TOMADA DE CONTAS ESPECIAL. IRREGULARIDADE DAS CONTAS. DÉBITO. MULTA. DECLARAÇÃO DE INIDONEIDADE. INABILITAÇÃO PARA O EXERCÍCIO DE CARGO EM COMISSÃO OU FUNÇÃO DE CONFIANÇA. RECURSOS DE RECONSIDERAÇÃO. CONHECIMENTO. PROVIMENTO INTEGRAL PARA AFASTAR AS RESPONSABILIDADES DOS RECORRENTES. EXCLUSÃO DO DÉBITO, DA MULTA E DA INABILITAÇÃO. CONTAS REGULARES. MANUTENÇÃO DA DECISÃO EM RELAÇÃO AOS DEMAIS RESPONSÁVEIS. EMBARGOS DE DECLARAÇÃO. CONHECIMENTO E REJEIÇÃO. RECURSO DE RECONSIDERAÇÃO. CONHECIMENTO. N [...]

**Sinais automáticos:** Relatório: 7559/7568 = 1.00; Voto: 43498/43700 = 1.00; Acórdão: 985/986 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="normal_0_0">Como visto no relatório precedente, examinam-se, nesta fase processual, embargos de declaração opostos por Flávio Nunes de Sousa, José de Anchieta Anastácio Rodrigues de Lima e Livramento Construções, Serviços e Projetos Eireli (peça 674) ao <acordao_decisao_tcu colegiado="Plenário" numero="393" ano="2024" >Acórdão 393/2024-TCU-Plenário</acordao_decisao_tcu>, por meio do qual esta Corte resolveu conhecer e rejeitar os aclaratórios opostos ao <acordao_decisao_tcu colegiado=" [...]
```

**Texto extraído (início do Voto):**

> Como visto no relatório precedente, examinam-se, nesta fase processual, embargos de declaração opostos por Flávio Nunes de Sousa, José de Anchieta Anastácio Rodrigues de Lima e Livramento Construções, Serviços e Projetos Eireli (peça 674) ao Acórdão 393/2024-TCU-Plenário, por meio do qual esta Corte resolveu conhecer e rejeitar os aclaratórios opostos ao Acórdão 1.532/2023-TCU-Plenário pelos referidos responsáveis, aresto que, a seu turno, conheceu e negou provimento ao recurso de reconsideração [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C9. Acórdão 1766/2025-Plenário (`ACORDAO-COMPLETO-2723132`)

**Tipo de processo:** REPRESENTAÇÃO (REPR)  
**Assunto:** Representação a respeito de possíveis irregularidades ocorridas em pregão eletrônico cujo objeto consiste no registro de preços para aquisição de equipamentos de microinformática.  
**Entrou no recorte por:** regime 14.133  
**Sumário:** REPRESENTAÇÃO. POSSÍVEL IRREGULARIDADE EM PREGÃO ELETRÔNICO PROMOVIDO PELO CONSELHO FEDERAL DE MEDICINA (CFM). NÃO OBSERVÂNCIA DO BENEFÍCIO DE PREFERÊNCIA PREVISTO NA LEI COMPLEMENTAR 123/2006 PARA MICROEMPRESAS E EMPRESAS DE PEQUENO PORTE (ME/EPP), NOS CASOS DE EMPATE FICTO E MODO DE DISPUTA ABERTO E FECHADO. FALHA NO SISTEMA DE COMPRAS DO GOVERNO FEDERAL. OITIVA DA SECRETARIA DE GESTÃO E INOVAÇÃO DO MINISTÉRIO DA GESTÃO E DA INOVAÇÃO EM SERVIÇOS PÚBLICOS (SEGES/MGI). INTERPRETAÇÃO EQUIVOCADA D [...]

**Sinais automáticos:** Relatório: 88266/88344 = 1.00; Voto: 15768/15770 = 1.00; Acórdão: 2621/2621 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p>Em exame representação a respeito de possíveis irregularidades ocorridas no Pregão 90019/2024, realizado pelo Conselho Federal de Medicina, com valor estimado de R$ 6.832.603,28, cujo objeto consiste no Registro de Preços para aquisição de equipamentos de microinformática - mini desktop, notebook, tablet, impressoras, scanners e codec.</p><p>A licitação foi dividida em sete itens, com critério de julgamento de menor preço por item e modo de disputa aberto e fechado.</p><p>A Marumbi Tecnologia [...]
```

**Texto extraído (início do Voto):**

> Em exame representação a respeito de possíveis irregularidades ocorridas no Pregão 90019/2024, realizado pelo Conselho Federal de Medicina, com valor estimado de R$ 6.832.603,28, cujo objeto consiste no Registro de Preços para aquisição de equipamentos de microinformática - mini desktop, notebook, tablet, impressoras, scanners e codec. A licitação foi dividida em sete itens, com critério de julgamento de menor preço por item e modo de disputa aberto e fechado. A Marumbi Tecnologia Ltda., represe [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C10. Acórdão 2110/2025-Plenário (`ACORDAO-COMPLETO-2692717`)

**Tipo de processo:** RELATÓRIO DE AUDITORIA (RA)  
**Assunto:** Relatório de Auditoria para avaliar as transferências voluntárias do Ministério da Agricultura e Pecuária destinadas à adequação de estradas vicinais.  
**Entrou no recorte por:** regime ambos  
**Sumário:** AUDITORIA DE CONFORMIDADE. MINISTÉRIO DA AGRICULTURA E PECUÁRIA. TRANSFERÊNCIAS VOLUNTÁRIAS. ADEQUAÇÃO DE ESTRADAS VICINAIS. FALTA DE ESTRUTURAÇÃO E INSTITUCIONALIZAÇÃO DA POLÍTICA PÚBLICA. PROJETOS COM CARACTERIZAÇÃO INDEVIDA. INDISPONIBILIDADE DE DADOS NECESSÁRIOS PARA O ACOMPANHAMENTO E CONTROLE DOS CONVÊNIOS. INSUFICIÊNCIA DO ACOMPANHAMENTO PELO CONCEDENTE. DETERMINAÇÕES E RECOMENDAÇÕES. ABERTURA DE PROCESSOS APARTADOS PARA APURAÇÃO DE RESPONSABILIDADES POR OUTRAS FALHAS IDENTIFICADAS.

**Sinais automáticos:** Relatório: 142633/142647 = 1.00; Voto: 21269/21284 = 1.00; Acórdão: 9704/9705 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe">Trata-se de auditoria instaurada por força do <acordao_decisao_tcu colegiado="Plenário" numero="392" ano="2024" >Acórdão 392/2024-TCU-Plenário</acordao_decisao_tcu>, da minha relatoria, prolatado no âmbito da solicitação do Congresso Nacional (SCN), para que o Tribunal fiscalizasse os recursos destinados a projetos de adequação de estradas vicinais em Mato Grosso.</p><p class="tCU_-_Epígrafe">A SCN foi motivada pela relevância material das transferências voluntárias do [...]
```

**Texto extraído (início do Voto):**

> Trata-se de auditoria instaurada por força do Acórdão 392/2024-TCU-Plenário, da minha relatoria, prolatado no âmbito da solicitação do Congresso Nacional (SCN), para que o Tribunal fiscalizasse os recursos destinados a projetos de adequação de estradas vicinais em Mato Grosso. A SCN foi motivada pela relevância material das transferências voluntárias do Ministério da Agricultura e Pecuária (Mapa) destinadas à adequação de estradas vicinais, particularmente no Estado do Mato Grosso. Conforme dado [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C11. Acórdão 2212/2025-Plenário (`ACORDAO-COMPLETO-2722482`)

**Tipo de processo:** REPRESENTAÇÃO (REPR)  
**Assunto:** Pedido de reexame interposto contra acórdão proferido em representação sobre possíveis fraudes em pregões eletrônicos para aquisição de impresssoras, laminadoras e insumos para a utilização destes equipamentos.  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “LICITA”)  
**Sumário:** REPRESENTAÇÃO. CONSELHO FEDERAL DE ENGENHARIA E AGRONOMIA. FORNECIMENTO DE PRODUTOS PARA IMPRESSÃO. FRAUDE À LICITAÇÃO. DECLARAÇÃO DE INIDONEIDADE. PEDIDO DE REEXAME. NEGATIVA DE PROVIMENTO.

**Sinais automáticos:** Relatório: 23791/23818 = 1.00; Voto: 5407/5417 = 1.00; Acórdão: 453/454 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="0_-_Tópico_1"> Trata-se de pedido de reexame interposto pelas empresas Quartzo da Amazônia Engenharia de Defesa e Controle Ltda. e Quartzo Engenharia de Defesa, Indústria e Comércio Ltda. contra o <acordao_decisao_tcu colegiado="Plenário" numero="29" ano="2024" >Acórdão 29/2024-Plenário</acordao_decisao_tcu>, proferido em representação (peças 150 e 161). </p><p class="0_-_Tópico_1">2. A representação versou sobre fraude identificada nos Pregões Eletrônicos 12/2021 (anulado), 13/2021 (r [...]
```

**Texto extraído (início do Voto):**

> Trata-se de pedido de reexame interposto pelas empresas Quartzo da Amazônia Engenharia de Defesa e Controle Ltda. e Quartzo Engenharia de Defesa, Indústria e Comércio Ltda. contra o Acórdão 29/2024-Plenário, proferido em representação (peças 150 e 161). 2. A representação versou sobre fraude identificada nos Pregões Eletrônicos 12/2021 (anulado), 13/2021 (revogado) e 13/2022 (concluído), sob o sistema de regime de preços, promovidos pelo Conselho Federal de Engenharia e Agronomia (Confea), para [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C12. Acórdão 9178/2024-Primeira Câmara (`ACORDAO-COMPLETO-2675868`)

**Tipo de processo:** TOMADA DE CONTAS ESPECIAL (TCE)  
**Assunto:** Tomada de contas especial instaurada em razão da falta de devolução de saldo de recursos de Convênio celebrado com a Prefeitura Municipal de Nova Iguaçu/RJ.  
**Entrou no recorte por:** regime 8.666  
**Sumário:** TOMADA DE CONTAS ESPECIAL. FUNDO NACIONAL DE SAÚDE. CONVÊNIO. NÃO EXECUÇÃO DO OBJETO PACTUADO. DEVOLUÇÃO DOS RECURSOS. CITAÇÃO E AUDIÊNCIAS. ACOLHIMENTO PARCIAL DAS RAZÕES DE JUSTIFICATIVA. EXCLUSÃO DE UM RESPONSÁVEL DO PROCESSO, DADA A NULIDADE DE SUA AUDIÊNCIA, POR FALECIMENTO. ARQUIVAMENTO DA TCE EM RELAÇÃO A OUTROS DOIS RESPONSÁVEIS, POR AUSÊNCIA DOS PRESSUPOSTOS DE CONSTITUIÇÃO E DE DESENVOLVIMENTO VÁLIDO E REGULAR DO PROCESSO. INFORMAÇÃO SOBRE. VALORES A RESTITUIR AO ENTE PELO FNS EM RAZÃO [...]

**Sinais automáticos:** Relatório: 96807/96855 = 1.00; Voto: 28632/28643 = 1.00; Acórdão: 2287/2287 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe"> Em exame, tomada de contas especial (TCE) instaurada pelo Fundo Nacional de Saúde (FNS) contra o município de Nova Iguaçu/RJ, a Sra. Sheila Chaves Gama de Souza e o Sr. Nelson Roberto Bornier de Oliveira, ex-prefeitos, em razão da não devolução completa dos recursos não utilizados na execução do convênio 3329/2005[footnoteRef:2], celebrado com o Ministério da Saúde, cujo objeto foi descrito como "apoio técnico e financeiro para construção de mini-hospital no bairro de [...]
```

**Texto extraído (início do Voto):**

> Em exame, tomada de contas especial (TCE) instaurada pelo Fundo Nacional de Saúde (FNS) contra o município de Nova Iguaçu/RJ, a Sra. Sheila Chaves Gama de Souza e o Sr. Nelson Roberto Bornier de Oliveira, ex-prefeitos, em razão da não devolução completa dos recursos não utilizados na execução do convênio 3329/2005[footnoteRef:2], celebrado com o Ministério da Saúde, cujo objeto foi descrito como "apoio técnico e financeiro para construção de mini-hospital no bairro de Cabuçu". [2: Peça 2, p. 66- [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C13. Acórdão 15239/2021-Segunda Câmara (`ACORDAO-COMPLETO-2511748`)

**Tipo de processo:** REPRESENTAÇÃO (REPR)  
**Assunto:** REPRESENTAÇÃO. TCE-AC encaminha denúncia recebia por sua Ouvidoria noticiando supostas irregularidades nos Pregões Presenciais 41 e 43/2018, para aquisição de escavadeira e pá carregadeira, realizados pela PM de Marechal Thaumaturgo-AC, a cargo de recursos federais por transferências voluntárias - c [...]  
**Entrou no recorte por:** regime 8.666  
**Sumário:** REPRESENTAÇÃO. IRREGULARIDADE EM PREGÕES PRESENCIAIS. AQUISIÇÃO DE ESCAVADEIRA HIDRÁULICA E PÁ CARREGADEIRA. CONVÊNIO COM O MINISTÉRIO DA DEFESA. PROGRAMA CALHA NORTE. CLÁUSULAS RESTRITIVAS DE COMPETITIVIDADE. ESPECIFICAÇÕES E OBJETO DISTINTOS DOS PREVISTOS EM CONVÊNIO. ACOLHIMENTO PARCIAL DAS RAZÕES DE JUSTIFICATIVA. REVELIA DE UM DOS RESPONSÁVEIS. PROCEDÊNCIA PARCIAL. CIÊNCIA. ARQUIVAMENTO.

**Sinais automáticos:** Relatório: 31051/31077 = 1.00; Voto: 15006/15038 = 1.00; Acórdão: 3010/3010 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p> Relato o presente processo em razão de sorteio realizado nos termos do art. 18-B da Resolução TCU 175/2005 (peça 2).</p><p>2. Conforme assentado no relatório precedente, trata-se de representação formulada pelo Tribunal de Contas do Estado do Acre (TCE/AC), encaminhando denúncia oferecida contra a Prefeitura de Marechal Thaumaturgo/AC, referente a supostas irregularidades ocorridas nos Pregões Presenciais 41 e 43/2018, realizados para aquisição de escavadeira hidráulica sobre esteira e pá ca [...]
```

**Texto extraído (início do Voto):**

> Relato o presente processo em razão de sorteio realizado nos termos do art. 18-B da Resolução TCU 175/2005 (peça 2). 2. Conforme assentado no relatório precedente, trata-se de representação formulada pelo Tribunal de Contas do Estado do Acre (TCE/AC), encaminhando denúncia oferecida contra a Prefeitura de Marechal Thaumaturgo/AC, referente a supostas irregularidades ocorridas nos Pregões Presenciais 41 e 43/2018, realizados para aquisição de escavadeira hidráulica sobre esteira e pá carregadeira [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C14. Acórdão 923/2023-Plenário (`ACORDAO-COMPLETO-2585874`)

**Tipo de processo:** TOMADA DE CONTAS ESPECIAL (TCE)  
**Assunto:** Embargos de declaração contra decisão que julgou suas contas irregulares, condenou em débito e multa, bem como declarou a inidoneidade da empresa para licitar com a administração pública no âmbito de tomada de contas especial que apurou fatos decorrentes da chamada Operação Voucher, investigada pe [...]  
**Entrou no recorte por:** regime 8.666  
**Sumário:** TOMADA DE CONTAS ESPECIAL. OPERAÇÃO VOUCHER. MINISTÉRIO DO TURISMO. PROJETO DE MOBILIZAÇÃO E QUALIFICAÇÃO NOS SEGMENTOS DE TURISMO NO ESTADO DO PARANÁ. APURAÇÃO DE FRAUDES E SIMULAÇÃO DE LICITAÇÃO. PARTICIPAÇÃO DE RESPONSÁVEIS PELO PROJETO COMO DIRIGENTES DE EMPRESAS CONTRATADAS. DIRECIONAMENTO. SUPERFATURAMENTO. FRAGILIDADES NAS JUSTIFICATIVAS DAS CONTRATAÇÕES. CARÊNCIA DE PROVAS DA EFETIVA EXECUÇÃO DE SERVIÇOS. EMPRESAS CONTRATADAS SEM FUNCIONÁRIOS E COM ENDEREÇO NA RESIDÊNCIA DOS SÓCIOS. PLAN [...]

**Sinais automáticos:** Relatório: 33948/33960 = 1.00; Voto: 69067/69105 = 1.00; Acórdão: 475/476 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p>Trata-se de embargos de declaração opostos ao <acordao_decisao_tcu colegiado="Plenário" numero="366" ano="2023" >Acórdão 366/2023-Plenário</acordao_decisao_tcu>, de minha relatoria, apresentados pelas empresas Alfama Processamento de Dados Ltda. e Maralfa Informática Ltda.</p><p>A decisão foi concebida no âmbito de processo de tomada de contas especial que apurou fatos decorrentes da chamada "Operação Voucher" investigada pela Polícia Federal e pela Controladoria-Geral da União (CGU), que ide [...]
```

**Texto extraído (início do Voto):**

> Trata-se de embargos de declaração opostos ao Acórdão 366/2023-Plenário, de minha relatoria, apresentados pelas empresas Alfama Processamento de Dados Ltda. e Maralfa Informática Ltda. A decisão foi concebida no âmbito de processo de tomada de contas especial que apurou fatos decorrentes da chamada "Operação Voucher" investigada pela Polícia Federal e pela Controladoria-Geral da União (CGU), que identificou indícios de fraude, direcionamento de licitações, superfaturamento e formação de quadrilh [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C15. Acórdão 3130/2021-Plenário (`ACORDAO-COMPLETO-2472263`)

**Tipo de processo:** RELATÓRIO DE ACOMPANHAMENTO (RACOM)  
**Assunto:** Embargos de Declaração opostos pela Ceptis Indústria e Comércio de Tintas e Sistemas S.A. e Sicpa Brasil Indústria de Tintas e Sistemas Ltda., contra o Acórdão 728/2020 (Peça 362), por meio do qual o Plenário deste Tribunal conheceu dos Agravos interpostos pelas empresas e negou provimento, mantendo [...]  
**Entrou no recorte por:** regime 8.666  
**Sumário:** ACOMPANHAMENTO. CASA DA MOEDA DO BRASIL. CONTRATAÇÃO DE SERVIÇOS TÉCNICOS ESPECIALIZADOS DE IMPLEMENTAÇÃO DO SISTEMA DE CONTROLE DE BEBIDAS (SICOBE). PROVIDÊNCIAS PARA O CUMPRIMENTO DE DETERMINAÇÕES DO TCU. OPERAÇÕES VÍCIOS E ESFINGE DA POLÍCIA FEDERAL. CAUTELAR DE INDISPONIBILIDADE DE BENS. SUSPENSÃO CAUTELAR DOS INVESTIMENTOS EM CURSO OU PREVISTOS NO CONTRATO DE PARCERIA CMB-CEPTIS. REALIZAÇÃO DE PAGAMENTO SOMENTE DOS CUSTOS EFETIVAMENTE INCORRIDOS E COMPROVADOS DE OPERAÇÃO E MANUTENÇÃO DO SIS [...]

**Sinais automáticos:** Relatório: 82922/83009 = 1.00; Voto: 69976/70049 = 1.00; Acórdão: 4755/4764 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p> Cuida-se originariamente, de processo versando sobre o Acompanhamento realizado na Casa da Moeda do Brasil (CMB), objetivando analisar as ações realizadas pela entidade visando à contratação de serviços técnicos especializados para implementação do Sistema de Controle de Bebidas (Sicobe), as providências levadas a efeito para o cumprimento das determinações exaradas pelo Tribunal em razão das Operações Vícios e Esfinge da Polícia Federal, bem como o monitoramento do andamento do Pregão Prese [...]
```

**Texto extraído (início do Voto):**

> Cuida-se originariamente, de processo versando sobre o Acompanhamento realizado na Casa da Moeda do Brasil (CMB), objetivando analisar as ações realizadas pela entidade visando à contratação de serviços técnicos especializados para implementação do Sistema de Controle de Bebidas (Sicobe), as providências levadas a efeito para o cumprimento das determinações exaradas pelo Tribunal em razão das Operações Vícios e Esfinge da Polícia Federal, bem como o monitoramento do andamento do Pregão Presencia [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C16. Acórdão 335/2025-Plenário (`ACORDAO-COMPLETO-2668956`)

**Tipo de processo:** RELATÓRIO DE AUDITORIA (RA)  
**Assunto:** Auditoria realizada, no âmbito do Fiscobras 2018, na contratação integrada do lote 5 da BR-116/BA (entre o km 334,23 e o km 387,41), que compreende a elaboração dos projetos básico e executivo de engenharia; e a execução das obras de construção, duplicação, implantação de vias laterais, adequação de [...]  
**Entrou no recorte por:** regime 8.666  
**Sumário:** AUDITORIA. FISCOBRAS 2018. LOTE 5 DA BR116/BA. CONTRATAÇÃO DE REMANESCENTE DO CONTRATO SR-05/00878/2014. RATIFICAÇÃO DE DETERMINAÇÃO. APENSAMENTO. ENCERRAMENTO.

**Sinais automáticos:** Relatório: 24850/24881 = 1.00; Voto: 11703/11722 = 1.00; Acórdão: 1109/1113 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="#Normal"/><p class="#Normal">Em exame, relatório de auditoria (Fiscobras 2018) no contrato SR-05/00878/2014[footnoteRef:1], firmado entre o DNIT e o Consórcio HAP-Planex-Convap para a elaboração dos projetos básico e executivo de engenharia, bem como para a execução das obras de construção, duplicação, implantação de vias laterais, adequação de capacidade, restauração com melhoramentos e obras-de-arte especiais do lote 5 da BR-116/BA (entre o km 334,23 e o km 387,41). [1: Decorrente do [...]
```

**Texto extraído (início do Voto):**

> Em exame, relatório de auditoria (Fiscobras 2018) no contrato SR-05/00878/2014[footnoteRef:1], firmado entre o DNIT e o Consórcio HAP-Planex-Convap para a elaboração dos projetos básico e executivo de engenharia, bem como para a execução das obras de construção, duplicação, implantação de vias laterais, adequação de capacidade, restauração com melhoramentos e obras-de-arte especiais do lote 5 da BR-116/BA (entre o km 334,23 e o km 387,41). [1: Decorrente do edital RDC presencial 292/2014-05 - co [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C17. Acórdão 2204/2024-Plenário (`ACORDAO-COMPLETO-2683115`)

**Tipo de processo:** SOLICITAÇÃO DO CONGRESSO NACIONAL (SCN)  
**Assunto:** Solicitação do Congresso Nacional em que são requeridas informações sobre possíveis indícios de fraudes no Instituto Nacional do Seguro Social (INSS) relacionadas aos descontos realizados por associações.  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “licita”)  
**Sumário:** SOLICITAÇÃO DO CONGRESSO NACIONAL. FRAUDES DO INSS RELATIVAS A DESCONTOS REALIZADOS POR ASSOCIAÇÕES. REQUERIMENTO CONTEMPLADO POR SOLICITAÇÃO ANTERIOR. CONHECIMENTO. COMUNICAÇÕES. ARQUIVAMENTO.

**Sinais automáticos:** Relatório: 6918/6925 = 1.00; Voto: 3255/3258 = 1.00; Acórdão: 1504/1507 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe">Em julgamento, solicitação de informações, formulada pela Comissão de Fiscalização Financeira e Controle (CFFC) da Câmara dos Deputados, acerca de possíveis indícios de fraudes no Instituto Nacional do Seguro Social (INSS), relacionadas aos descontos realizados por associações. A solicitação decorre de aprovação, por essa comissão, do Requerimento 153/2024-CFFC, de autoria do Deputado Evair Vieira de Melo.</p><p class="tCU_-_Epígrafe">2. Solicita-se ao Tribunal de Conta [...]
```

**Texto extraído (início do Voto):**

> Em julgamento, solicitação de informações, formulada pela Comissão de Fiscalização Financeira e Controle (CFFC) da Câmara dos Deputados, acerca de possíveis indícios de fraudes no Instituto Nacional do Seguro Social (INSS), relacionadas aos descontos realizados por associações. A solicitação decorre de aprovação, por essa comissão, do Requerimento 153/2024-CFFC, de autoria do Deputado Evair Vieira de Melo. 2. Solicita-se ao Tribunal de Contas da União que responda aos seguintes questionamentos: [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C18. Acórdão 8765/2021-Primeira Câmara (`ACORDAO-COMPLETO-2473578`)

**Tipo de processo:** TOMADA DE CONTAS ESPECIAL (TCE)  
**Assunto:** Recursos de reconsideração interpostos contra o Acórdão 6.649/2020-TCU-Primeira Câmara, que julgou irregulares as contas dos recorrentes com imputação de débito e aplicação de multas em razão de irregularidades na aplicação de recursos do SUS para compra de equipamentos médicos pelo município de Cam [...]  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “LICITA”)  
**Sumário:** TOMADA DE CONTAS ESPECIAL. RECURSOS DO SUS. MUNICÍPIO DE CAMPO GRANDE/MS. IRREGULARIDADES NA LICITAÇÃO E NO CONTRATO DE LOCAÇÃO DE EQUIPAMENTOS HOSPITALARES PARA O SERVIÇO DE ATENDIMENTO MÓVEL DE URGÊNCIA (SAMU). SUPERFATURAMENTO. NÃO PARCELAMENTO DO OBJETO DA LICITAÇÃO. CONTAS IRREGULARES DA EMPRESA CONTRATADA, DO SECRETÁRIO DE SAÚDE, DO PREGOEIRO E DO COORDENADOR DE COMPRAS. DÉBITO. MULTAS. RECURSOS DE RECONSIDERAÇÃO. ARGUMENTOS INSUFICIENTES PARA REFORMA DO JULGADO. CONHECIMENTO E NEGATIVA DE [...]

**Sinais automáticos:** Relatório: 40579/40589 = 1.00; Voto: 5618/5619 = 1.00; Acórdão: 907/908 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p>Em julgamento, recursos de reconsideração interpostos por Jamal Mohamed Salem, HBR Medical Equipamentos Hospitalares Ltda., Estevão Silva de Albuquerque, e Mário Justiniano de Souza Filho contra o <acordao_decisao_tcu colegiado="Primeira Câmara" numero="6649" ano="2020" >Acórdão 6.649/2020-TCU-Primeira Câmara</acordao_decisao_tcu>.</p><p>Por meio do acórdão recorrido, o Tribunal julgou irregulares as contas dos recorrentes, aplicando-lhes multa e imputando débito, solidariamente, a Jamal Moha [...]
```

**Texto extraído (início do Voto):**

> Em julgamento, recursos de reconsideração interpostos por Jamal Mohamed Salem, HBR Medical Equipamentos Hospitalares Ltda., Estevão Silva de Albuquerque, e Mário Justiniano de Souza Filho contra o Acórdão 6.649/2020-TCU-Primeira Câmara. Por meio do acórdão recorrido, o Tribunal julgou irregulares as contas dos recorrentes, aplicando-lhes multa e imputando débito, solidariamente, a Jamal Mohamed Salem e à empresa HBR, em razão de irregularidades na aplicação de recursos do Sistema Único de Saúde [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C19. Acórdão 680/2024-Plenário (`ACORDAO-COMPLETO-2655005`)

**Tipo de processo:** SOLICITAÇÃO DO CONGRESSO NACIONAL (SCN)  
**Assunto:** Solicitação do Congresso Nacional em que se requer a realização de auditoria sobre a necessidade, viabilidade econômica e custos do afretamento por 10 anos do Floating Storage and Regasification Unit (FSRU) Sequoia.  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “licita”)  
**Sumário:** SOLICITAÇÃO DO CONGRESSO NACIONAL. SENADO FEDERAL. FISCALIZAÇÃO SOBRE VIABILIDADE ECONÔMIA E CUSTOS DE AFRETAMENTO DE PROJETOS DA PETROBRAS. DILIGÊNCIAS. ENCAMINHAMENTO DE INFORMAÇÕES. ATENDIMENTO INTEGRAL. CIÊNCIA. ARQUIVAMENTO.

**Sinais automáticos:** Relatório: 18313/18316 = 1.00; Voto: 4539/4542 = 1.00; Acórdão: 2321/2321 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe">Trata-se de Solicitação do Congresso Nacional consubstanciada no Ofício 1.413, do Senado Federal, de 27/12/2023, (peça 3. p. 1), por meio do qual o Senador Rodrigo Pacheco, presidente do Senado Federal, encaminha o Requerimento 1.036, de 2023 (peça 3, p. 2). O documento encaminhado, de autoria do Senador Laércio Oliveira, requer do TCU a realização de auditoria sobre a necessidade, viabilidade econômica e custos do afretamento do <i>Floating Storage Regasification Unit< [...]
```

**Texto extraído (início do Voto):**

> Trata-se de Solicitação do Congresso Nacional consubstanciada no Ofício 1.413, do Senado Federal, de 27/12/2023, (peça 3. p. 1), por meio do qual o Senador Rodrigo Pacheco, presidente do Senado Federal, encaminha o Requerimento 1.036, de 2023 (peça 3, p. 2). O documento encaminhado, de autoria do Senador Laércio Oliveira, requer do TCU a realização de auditoria sobre a necessidade, viabilidade econômica e custos do afretamento do Floating Storage Regasification Unit (FRSU) Sequoia, firmado entre [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C20. Acórdão 25/2026-Plenário (`ACORDAO-COMPLETO-2740202`)

**Tipo de processo:** DENÚNCIA (DEN)  
**Assunto:** Denúncia a respeito de possíveis irregularidades em pregão eletrônico que tem por objeto o registro de preços de serviços continuados de apoio técnico e fiscalização em engenharia e arquitetura, com dedicação exclusiva de mão de obra.  
**Entrou no recorte por:** regime 14.133  
**Sumário:** DENÚNCIA. CONHECIMENTO. PROIBIÇÃO DE CONSÓRCIOS DE LICITANTE. USO DO PREGÃO PARA CONTRATAÇÃO DE SERVIÇOS CONTINUADOS DE APOIO TÉCNICO E FISCALIZAÇÃO NAS ÁREAS DE ENGENHARIA E ARQUITETURA COM DEDICAÇÃO EXCLUSIVA DE MÃO DE OBRA. OITIVA PRÉVIA. PROCEDÊNCIA PARCIAL. DETERMINAÇÃO PARA NÃO RENOVAÇÃO DOS CONTRATOS DECORRENTES DO CERTAME. CIENTIFICAÇÕES. ARQUIVAMENTO.

**Sinais automáticos:** Relatório: 20668/20674 = 1.00; Voto: 19747/19765 = 1.00; Acórdão: 2462/2462 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe">Cuidam os autos de denúncia, com pedido de medida cautelar, a respeito de possíveis irregularidades no Pregão Eletrônico 90.010/2025, conduzido pela Fundação Universidade Federal de Ciências da Saúde de Porto Alegre (UFCSPA), cujo valor estimado é de R$ 3.350.306,64 e tem por objeto o registro de preços de serviços continuados de apoio técnico e fiscalização em engenharia e arquitetura, com dedicação exclusiva de mão de obra.</p><p class="tCU_-_Epígrafe">2. Em síntese, [...]
```

**Texto extraído (início do Voto):**

> Cuidam os autos de denúncia, com pedido de medida cautelar, a respeito de possíveis irregularidades no Pregão Eletrônico 90.010/2025, conduzido pela Fundação Universidade Federal de Ciências da Saúde de Porto Alegre (UFCSPA), cujo valor estimado é de R$ 3.350.306,64 e tem por objeto o registro de preços de serviços continuados de apoio técnico e fiscalização em engenharia e arquitetura, com dedicação exclusiva de mão de obra. 2. Em síntese, o denunciante sustentou basicamente duas irregularidade [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C21. Acórdão 2494/2022-Primeira Câmara (`ACORDAO-COMPLETO-2519003`)

**Tipo de processo:** APOSENTADORIA (APOS)  
**Assunto:** PESSOAL. APOSENTADORIA. QUINTOS.  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “DISPENSA”)  
**Sumário:** PESSOAL. APOSENTADORIA. "QUINTOS" CONCEDIDOS APÓS 8/4/1998. RE 638.115/CE. VANTAGEM CONCEDIDA ADMINISTRATIVAMENTE. ILEGALIDADE E NEGATIVA DE REGISTRO. DISPENSA DE DEVOLUÇÃO DOS VALORES INDEVIDAMENTE RECEBIDOS EM BOA-FÉ. DETERMINAÇÕES.

**Sinais automáticos:** Relatório: 14146/14150 = 1.00; Voto: 2884/2887 = 1.00; Acórdão: 1462/1462 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe">Cuidam os autos de aposentadoria da servidora Olinda Maria Pizzatto Vianna Bertola no cargo de Técnico Judiciário do Tribunal Regional Federal (TRF) da 9ª Região, com vigência a contar de 10/2/2020 e com fundamento no art. 6º da Emenda Constitucional 41/2003.</p><p class="tCU_-_Epígrafe">2. A Sefip e o Ministério Público propuseram a ilegalidade da aposentadoria em exame por verificarem que houve concessão da vantagem dos "quintos" com base em tempo de função exercido p [...]
```

**Texto extraído (início do Voto):**

> Cuidam os autos de aposentadoria da servidora Olinda Maria Pizzatto Vianna Bertola no cargo de Técnico Judiciário do Tribunal Regional Federal (TRF) da 9ª Região, com vigência a contar de 10/2/2020 e com fundamento no art. 6º da Emenda Constitucional 41/2003. 2. A Sefip e o Ministério Público propuseram a ilegalidade da aposentadoria em exame por verificarem que houve concessão da vantagem dos "quintos" com base em tempo de função exercido posteriormente à publicação da Lei 9.624/1998, que defin [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C22. Acórdão 3155/2024-Primeira Câmara (`ACORDAO-COMPLETO-2645306`)

**Tipo de processo:** REPRESENTAÇÃO (REPR)  
**Assunto:** Representação acerca de possíveis irregularidades ocorridas no Pregão Eletrônico SRP 4/2021, conduzido pela Fundação Universidade Federal do Amapá, o qual teve por objeto a aquisição de até quinhentas miniusinas fotovoltaicas  
**Entrou no recorte por:** regime 8.666  
**Sumário:** REPRESENTAÇÃO. UNIVERSIDADE FEDERAL DO AMAPÁ. PREGÃO ELETRÔNICO SRP 4/2021. AQUISIÇÃO DE MINIUSINAS FOTOVOLTAICAS. DESCUMPRIMENTO DE REQUISITOS DO EDITAL DE LICITAÇÃO. APRESENTAÇÃO DE ATESTADOS SUPOSTAMENTE FALSOS POR LICITANTE. AUSÊNCIA DE PREVISÃO DE SERVIÇOS DE MANUTENÇÃO CORRETIVA E PREVENTIVA APÓS O PERÍODO DE GARANTIA CONTRATUAL. CONTRATO RESCINDIDO. AUSÊNCIA DE DISPÊNDIO DE RECURSOS FEDERAIS. AUDIÊNCIA DOS RESPONSÁVEIS. ACOLHIMENTO DAS RAZÕES DE JUSTIFICATIVA DE UM DELES. REVELIA DO OUTRO [...]

**Sinais automáticos:** Relatório: 31941/31949 = 1.00; Voto: 8973/8977 = 1.00; Acórdão: 1322/1322 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe">Cuidam os autos de representação acerca de possíveis irregularidades ocorridas no Pregão Eletrônico SRP 4/2021, conduzido pela Fundação Universidade Federal do Amapá (Unifap). A licitação teve como objeto a aquisição de até 500 (quinhentas) miniusinas fotovoltaicas, com valor estimado de R$ 11.010.343,00.</p><p class="tCU_-_Epígrafe">Em 24/11/2021, foi assinada a ata de registro de preços decorrente do certame. Em seguida, em 1º/12/2021, foi firmado o Contrato 39/2021, [...]
```

**Texto extraído (início do Voto):**

> Cuidam os autos de representação acerca de possíveis irregularidades ocorridas no Pregão Eletrônico SRP 4/2021, conduzido pela Fundação Universidade Federal do Amapá (Unifap). A licitação teve como objeto a aquisição de até 500 (quinhentas) miniusinas fotovoltaicas, com valor estimado de R$ 11.010.343,00. Em 24/11/2021, foi assinada a ata de registro de preços decorrente do certame. Em seguida, em 1º/12/2021, foi firmado o Contrato 39/2021, entre a Unifap e a empresa CGM Manutenção Elétrica Ltda [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C23. Acórdão 898/2021-Plenário (`ACORDAO-COMPLETO-2473541`)

**Tipo de processo:** REPRESENTAÇÃO (REPR)  
**Assunto:** Representação sobre possíveis irregularidades em pregão cujo objeto foi a constituição de ata de registro de preços para a aquisição de mobiliário. Análise de respostas às oitivas.  
**Entrou no recorte por:** regime 8.666  
**Sumário:** REPRESENTAÇÃO. CERTAME PARA A CONTRATAÇÃO DE MOBILIÁRIO. INDÍCIOS DE SOBREPREÇO, DE CERCEAMENTO À COMPETITIVIDADE E DE DIRECIONAMENTO DAS LICITAÇÕES. CONCESSÃO DE MEDIDA CAUTELAR PARA SUSPENDER A LICITAÇÃO EM ANDAMENTO E NOVAS CONTRATAÇÕES RELACIONADAS À ATA DE REGISTRO DE PREÇOS. OITIVAS. REPRESENTAÇÃO PARCIALMENTE PROCEDENTE. FIXAÇÃO DE PRAZO PARA ANULAÇÃO DO CERTAME LICITATÓRIO. CONSTITUIÇÃO DE APARTADO PARA EXAME DAS CONDUTAS DOS RESPONSÁVEIS.

**Sinais automáticos:** Relatório: 151532/151599 = 1.00; Voto: 25425/25444 = 1.00; Acórdão: 4140/4140 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p> Cuidam os autos de representação da Secretaria de Controle Externo de Aquisições Logísticas (Selog), apontando possíveis irregularidades no Pregão 9/2020, promovido pelo Conselho Regional de Engenharia e Agronomia do Estado de São Paulo (Crea-SP), cujo objeto foi a constituição de ata de registro de preços para a aquisição de mobiliário.</p><p>2. A empresa Fortline Indústria e Comércio de Móveis Ltda. foi a vencedora dos quatro grupos de itens do certame, pelo valor total de R$ 52.250.000,00 [...]
```

**Texto extraído (início do Voto):**

> Cuidam os autos de representação da Secretaria de Controle Externo de Aquisições Logísticas (Selog), apontando possíveis irregularidades no Pregão 9/2020, promovido pelo Conselho Regional de Engenharia e Agronomia do Estado de São Paulo (Crea-SP), cujo objeto foi a constituição de ata de registro de preços para a aquisição de mobiliário. 2. A empresa Fortline Indústria e Comércio de Móveis Ltda. foi a vencedora dos quatro grupos de itens do certame, pelo valor total de R$ 52.250.000,00, montante [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C24. Acórdão 1617/2023-Primeira Câmara (`ACORDAO-COMPLETO-2563274`)

**Tipo de processo:** REPRESENTAÇÃO (REPR)  
**Assunto:** Representação autuada a partir de documentação encaminhada pelo Tribunal de Contas do Estado da Paraíba a respeito de possíveis irregularidades identificadas na Inexigibilidade de Licitação 24/2019, promovida pela Secretaria de Estado da Saúde da Paraíba (SES/PB), cujo objeto foi o credenciamento de [...]  
**Entrou no recorte por:** regime 8.666  
**Sumário:** REPRESENTAÇÃO. POSSÍVEIS IRREGULARIDADES EM CREDENCIAMENTO DE SERVIÇOS MÉDICOS NA ESPECIALIDADE DE OFTALMOLOGIA PARA REALIZAÇÃO DE CIRURGIAS, PROMOVIDO PELA SECRETARIA DE ESTADO DA SAÚDE DA PARAÍBA (SES/PB). DILIGÊNCIAS. NÃO ATENDIMENTO PARCIAL. CIÊNCIA DO INADIMPLEMENTO. DETERMINAÇÃO PARA ENCAMINHAMENTODAS INFORMAÇÕES.

**Sinais automáticos:** Relatório: 13098/13103 = 1.00; Voto: 5104/5104 = 1.00; Acórdão: 2617/2617 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe"> Tratam os autos de representação autuada a partir de documentação encaminhada pelo Tribunal de Contas do Estado da Paraíba a respeito de possíveis irregularidades identificadas na Inexigibilidade de Licitação 24/2019, promovida pela Secretaria de Estado da Saúde da Paraíba (SES/PB), cujo objeto foi o credenciamento de serviços médicos na especialidade de oftalmologia para realização de cirurgias de facoemulsificação com implante de lente intraocular dobrável, para aten [...]
```

**Texto extraído (início do Voto):**

> Tratam os autos de representação autuada a partir de documentação encaminhada pelo Tribunal de Contas do Estado da Paraíba a respeito de possíveis irregularidades identificadas na Inexigibilidade de Licitação 24/2019, promovida pela Secretaria de Estado da Saúde da Paraíba (SES/PB), cujo objeto foi o credenciamento de serviços médicos na especialidade de oftalmologia para realização de cirurgias de facoemulsificação com implante de lente intraocular dobrável, para atender aos usuários do Sistema [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C25. Acórdão 1623/2026-Plenário (`ACORDAO-COMPLETO-2771003`)

**Tipo de processo:** SOLICITAÇÃO DO CONGRESSO NACIONAL (SCN)  
**Assunto:** Solicitação do Congresso Nacional em que são requeridas informações sobre a assunção direta da execução da 1ª etapa do Píer T do Corredor Leste de Exportação (Corex) do Porto de Paranaguá pela empresa BTG Commodities Sertrading.  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “licita”)  
**Sumário:** SOLICITAÇÃO DO CONGRESSO NACIONAL. ADMINISTRAÇÃO DOS PORTOS DE PARANAGUÁ E ANTONINA. INFORMAÇÕES SOBRE A ASSUNÇÃO DIRETA DA EXECUÇÃO DA 1ª ETAPA DO PÍER T DO CORREDOR LESTE DE EXPORTAÇÃO (COREX) DO PORTO DE PARANAGUÁ PELA EMPRESA BTG COMMODITIES SERTRADING. CONHECIMENTO. PRESTAÇÃO DE INFORMAÇÕES AO SOLICITANTE. ATENDIMENTO INTEGRAL.

**Sinais automáticos:** Relatório: 38897/38929 = 1.00; Voto: 5518/5521 = 1.00; Acórdão: 4153/4155 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe">Cuidam os autos de Solicitação do Congresso Nacional, formulada por meio do Ofício 041/2026/CFFC-P, de 13/5/2026, por meio do qual o Deputado Alexandre Lindenmeyer, na condição de Presidente da Comissão de Fiscalização Financeira e Controle da Câmara dos Deputados, encaminha o Requerimento 85/2026-CFFC, de autoria do Deputado Tadeu Veneri, com pedido de informações sobre a assunção direta da execução da 1ª etapa do Píer T do Corredor Leste de Exportação (Corex) do Porto [...]
```

**Texto extraído (início do Voto):**

> Cuidam os autos de Solicitação do Congresso Nacional, formulada por meio do Ofício 041/2026/CFFC-P, de 13/5/2026, por meio do qual o Deputado Alexandre Lindenmeyer, na condição de Presidente da Comissão de Fiscalização Financeira e Controle da Câmara dos Deputados, encaminha o Requerimento 85/2026-CFFC, de autoria do Deputado Tadeu Veneri, com pedido de informações sobre a assunção direta da execução da 1ª etapa do Píer T do Corredor Leste de Exportação (Corex) do Porto de Paranaguá pela empresa [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C26. Acórdão 7541/2023-Segunda Câmara (`ACORDAO-COMPLETO-2562420`)

**Tipo de processo:** REPRESENTAÇÃO (REPR)  
**Assunto:** Pedido de reexame interposto por Clauir Luiz Santos contra o Acórdão 2.175/2021-TCU-Segunda Câmara, relatoria do Ministro Bruno Dantas, mantido pelo Acórdão 10.330/2021-Segunda Câmara.  
**Entrou no recorte por:** regime 8.666  
**Sumário:** REPRESENTAÇÃO. CAIXA ECONÔMICA FEDERAL. PATROCÍNIO À CONFEDERAÇÃO NACIONAL DOS TRABALHADORES NA AGRICULTURA (CONTAG). QUARTA E QUINTA MARCHAS DAS MARGARIDAS. AUSÊNCIA DE JUSTIFICATIVA PARA A ESCOLHA DA CONTRATADA E DO VALOR DO PATROCÍNIO. AUDIÊNCIAS. ACOLHIMENTO TOTAL E PARCIAL PARA ALGUNS RESPONSÁVEIS. REJEIÇÃO DAS RAZÕES DE JUSTIFICATIVAS QUANTO AO VALOR DA CONTRATAÇÃO REFERENTE À QUARTA MARCHA DAS MARGARIDAS. MULTA. EMBARGOS DE DECLARAÇÃO. CONHECIMENTO. NÃO ACOLHIMENTO. PEDIDO DE REEXAME. PRE [...]

**Sinais automáticos:** Relatório: 44268/44277 = 1.00; Voto: 13967/13983 = 1.00; Acórdão: 700/703 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p> Trata-se de pedido de reexame interposto por Clauir Luiz Santos contra o <acordao_decisao_tcu colegiado="Segunda Câmara" numero="2175" ano="2021" >Acórdão 2.175/2021-TCU-Segunda Câmara</acordao_decisao_tcu>, relatoria do Ministro Bruno Dantas, mantido pelo <acordao_decisao_tcu colegiado="Segunda Câmara" numero="10330" ano="2021" >Acórdão 10.330/2021-Segunda Câmara</acordao_decisao_tcu>. </p><p>2. Em essência, a irregularidade tratada nos presentes autos (peça 144, p. 2-3) refere-se à:</p><p> [...]
```

**Texto extraído (início do Voto):**

> Trata-se de pedido de reexame interposto por Clauir Luiz Santos contra o Acórdão 2.175/2021-TCU-Segunda Câmara, relatoria do Ministro Bruno Dantas, mantido pelo Acórdão 10.330/2021-Segunda Câmara. 2. Em essência, a irregularidade tratada nos presentes autos (peça 144, p. 2-3) refere-se à: " (...) concessão do patrocínio, por terem deixado de apresentar justificativa de preço e razão da escolha do contratado, situação agravada pelas alterações no valor do patrocínio, que passou de R$ 40.000,00, i [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C27. Acórdão 1764/2022-Segunda Câmara (`ACORDAO-COMPLETO-2475216`)

**Tipo de processo:** TOMADA DE CONTAS ESPECIAL (TCE)  
**Assunto:** Tomada de Contas Especial instaurada pelo Fundo Nacional de Saúde em que se constatou a ocorrência de aquisição de medicamentos com utilização de recursos federais, sem a efetiva desoneração de ICMS.  
**Entrou no recorte por:** regime 8.666  
**Sumário:** TOMADA DE CONTAS ESPECIAL. AQUISIÇÃO DE MEDICAMENTOS COM RECURSOS DO FUNDO NACIONAL DE SAÚDE REPASSADOS AO FUNDO ESTADUAL. PAGAMENTOS EFETUADOS SEM A EFETIVA DESONERAÇÃO DE ICMS, EM DESCUMPRIMENTO AOS TERMOS EDITALÍCIOS. FALTA DE APRESENTAÇÃO DE ALGUNS COMPROVANTES DE ENTREGA DE MEDICAMENTOS. CITAÇÃO. LONGO TEMPO DECORRIDO DESDE A OCORRÊNCIA DOS FATOS. PREJUÍZO À AMPLA DEFESA DE TRÊS EMPRESAS CITADAS APENAS EM RELAÇÃO À APRESENTAÇÃO DE DOCUMENTAÇÃO. REVELIA DE ALGUNS RESPONSÁVEIS. ALEGAÇÕES DE D [...]

**Sinais automáticos:** Relatório: 72883/72923 = 1.00; Voto: 31862/31874 = 1.00; Acórdão: 5050/5052 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p> Submeto à apreciação deste Colegiado a Tomada de Contas Especial instaurada pelo Fundo Nacional de Saúde (FNS), em desfavor de João Soares Lyra Neto, ex-secretário de saúde do Estado de Pernambuco (gestão de 3/6/2008 a 30/3/2010), em razão de pagamentos irregulares relativos à aquisição de medicamentos, efetuados com a utilização de recursos federais repassados ao Fundo Estadual de Saúde de Pernambuco.</p><p>2. Foram constatadas as seguintes irregularidades que originaram as parcelas de débi [...]
```

**Texto extraído (início do Voto):**

> Submeto à apreciação deste Colegiado a Tomada de Contas Especial instaurada pelo Fundo Nacional de Saúde (FNS), em desfavor de João Soares Lyra Neto, ex-secretário de saúde do Estado de Pernambuco (gestão de 3/6/2008 a 30/3/2010), em razão de pagamentos irregulares relativos à aquisição de medicamentos, efetuados com a utilização de recursos federais repassados ao Fundo Estadual de Saúde de Pernambuco. 2. Foram constatadas as seguintes irregularidades que originaram as parcelas de débito inicial [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C28. Acórdão 1123/2026-Segunda Câmara (`ACORDAO-COMPLETO-2738934`)

**Tipo de processo:** TOMADA DE CONTAS ESPECIAL (TCE)  
**Assunto:** Tomada de contas especial, instaurada pelo Fundo Nacional de Saúde contra Télio Delmaschio Amigo, ex-sócio administrador da Drogaria e Perfumaria Silveira & Amigo Ltda., em razão da não comprovação da regular aplicação dos recursos públicos repassados no âmbito do Programa Farmácia Popular do Brasil [...]  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “DISPENSA”)  
**Sumário:** TOMADA DE CONTAS ESPECIAL. PROGRAMA FARMÁCIA POPULAR DO BRASIL. AUSÊNCIA DE DOCUMENTAÇÃO COMPROBATÓRIA DA AQUISIÇÃO DOS MEDICAMENTOS E DE SUAS DISPENSAÇÕES. VENDA A PESSOAS FALECIDAS. EMPRESA BAIXADA NO CNPJ. CITAÇÃO DO SÓCIO ADMINISTRADOR. ACOLHIMENTO DA DEFESA APENAS EM RELAÇÃO A UM DOS ACHADOS. CONTAS IRREGULARES. DÉBITO. MULTA.

**Sinais automáticos:** Relatório: 47319/47333 = 1.00; Voto: 10153/10159 = 1.00; Acórdão: 4067/4067 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p class="tCU_-_Epígrafe"></p><p class="tCU_-_Epígrafe"> Em exame tomada de contas especial (TCE) instaurada pelo Fundo Nacional de Saúde/Ministério da Saúde (FNS/MS) contra Télio Delmaschio Amigo, ex-sócio administrador da Drogaria e Perfumaria Silveira & Amigo Ltda., localizada no município de São Geraldo do Baixio/MG. A medida decorre da não comprovação da regular aplicação de recursos federais no âmbito do Programa Farmácia Popular do Brasil (PFPB).</p><p class="tCU_-_Epígrafe">2. As irregul [...]
```

**Texto extraído (início do Voto):**

> Em exame tomada de contas especial (TCE) instaurada pelo Fundo Nacional de Saúde/Ministério da Saúde (FNS/MS) contra Télio Delmaschio Amigo, ex-sócio administrador da Drogaria e Perfumaria Silveira & Amigo Ltda., localizada no município de São Geraldo do Baixio/MG. A medida decorre da não comprovação da regular aplicação de recursos federais no âmbito do Programa Farmácia Popular do Brasil (PFPB). 2. As irregularidades examinadas originam-se de constatações feitas pelo antigo Departamento Nacion [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C29. Acórdão 2112/2022-Plenário (`ACORDAO-COMPLETO-2551307`)

**Tipo de processo:** RELATÓRIO DE AUDITORIA (RA)  
**Assunto:** Auditoria realizada, no âmbito do Fiscobras/2022, na Ferrovia de Integração Oeste-Leste (Fiol) com o objetivo de fiscalizar as obras de construção do Lote 7F, localizado no segmento entre Caetité/BA e Barreiras/BA  
**Entrou no recorte por:** regime 8.666  
**Sumário:** AUDITORIA. FISCOBRAS 2022. OBRAS DE CONSTRUÇÃO DA FERROVIA DE INTEGRAÇÃO OESTE-LESTE (FIOL), NO TRECHO COMPREENDIDO ENTRE CAETITÉ/BA E BARREIRAS/BA, LOTE 7F. CONSTATAÇÃO DE PREJUÍZO AO ERÁRIO DECORRENTE DE USO DE CRITÉRIOS DE MEDIÇÃO EM DESACORDO COM O CONTRATO E DE DEFICIÊNCIA NO CONTROLE DE QUALIDADE DOS DORMENTES MONOBLOCO DE CONCRETO PROTENDIDO. PRONTIFICAÇÃO DA VALEC EM ADOTAR MEDIDAS PARA CORREÇÃO DOS ACHADOS. DETERMINAÇÕES PARA MONITORAR E AVALIAR A EFETIVIDADE DAS PROVIDÊNCIAS ADOTADAS. [...]

**Sinais automáticos:** Relatório: 67355/67373 = 1.00; Voto: 11324/11326 = 1.00; Acórdão: 2520/2520 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p> Em exame, auditoria realizada, no âmbito do Fiscobras/2022, na Ferrovia de Integração Oeste-Leste (Fiol) com o objetivo de fiscalizar as obras de construção do Lote 7F, localizado no segmento entre Caetité/BA e Barreiras/BA.</p><p>O trabalho consistiu em verificar se a execução das obras do referido lote está de acordo com o Contrato 60/2010, celebrado com o Consórcio Oeste Leste Barreiras, e com a legislação aplicável ao empreendimento.</p><p>Como resultado da fiscalização, a equipe apontou [...]
```

**Texto extraído (início do Voto):**

> Em exame, auditoria realizada, no âmbito do Fiscobras/2022, na Ferrovia de Integração Oeste-Leste (Fiol) com o objetivo de fiscalizar as obras de construção do Lote 7F, localizado no segmento entre Caetité/BA e Barreiras/BA. O trabalho consistiu em verificar se a execução das obras do referido lote está de acordo com o Contrato 60/2010, celebrado com o Consórcio Oeste Leste Barreiras, e com a legislação aplicável ao empreendimento. Como resultado da fiscalização, a equipe apontou os seguintes ac [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---

## C30. Acórdão 241/2023-Plenário (`ACORDAO-COMPLETO-2576659`)

**Tipo de processo:** REPRESENTAÇÃO (REPR)  
**Assunto:** Referendo de medida cautelar concedida em processo representação em que se examina a contratação de serviços técnicos de engenharia e arquitetura, incluindo consultoria, elaboração de projetos, planilhas orçamentárias e memoriais descritivos e fiscalização de obras.  
**Entrou no recorte por:** assunto/sumário cita licitação (termo: “LICITA”)  
**Sumário:** REPRESENTAÇÃO. LICITAÇÃO PARA CONTRATAÇÃO DE SERVIÇOS DE ENGENHARIA E ARQUITETURA. ADOÇÃO INDEVIDA DA MODALIDADE CONCORRÊNCIA DO TIPO TÉCNICA E PREÇO. CABIMENTO DE PREGÃO ELETRÔNICO. PONTUAÇÃO TÉCNICA EXCESSIVA E INJUSTIFICADA. OITIVA. ARGUMENTOS INSUFICIENTES PARA AFASTAR OS INDICATIVOS DE IRREGULARIDADES. ADOÇÃO DE MEDIDA CAUTELAR. SUSPENSÃO DA LICITAÇÃO OU DE ATOS DE EXECUÇÃO DE EVENTUAL CONTRATO ASSINADO. REFERENDO PELO PLENÁRIO.

**Sinais automáticos:** Relatório: 15638/15642 = 1.00; Voto: 3232/3233 = 1.00; Acórdão: 721/721 = 1.00; restos de HTML no texto extraído: 0 seção(ões).

**HTML original (início do Voto):**

```
<p> No intuito de contratar serviços técnicos de engenharia e arquitetura, incluindo consultoria, elaboração de projetos, planilhas orçamentárias e memoriais descritivos e fiscalização de obras, o CREA/MG lançou a Concorrência 002-A/2022, do tipo técnica e preço, com valor estimado de R$ 3.661.932,82.</p><p>2. Por meio desta representação, a empresa Ceppla Consultoria de Engenharia S.A. questiona a previsão de pontuação técnica para a licitante que comprovar experiência no uso da ferramenta tecn [...]
```

**Texto extraído (início do Voto):**

> No intuito de contratar serviços técnicos de engenharia e arquitetura, incluindo consultoria, elaboração de projetos, planilhas orçamentárias e memoriais descritivos e fiscalização de obras, o CREA/MG lançou a Concorrência 002-A/2022, do tipo técnica e preço, com valor estimado de R$ 3.661.932,82. 2. Por meio desta representação, a empresa Ceppla Consultoria de Engenharia S.A. questiona a previsão de pontuação técnica para a licitante que comprovar experiência no uso da ferramenta tecnológica de [...]

**Extração:** ____ (ok / parcial / erro)  **Observação:** ____  
**Recorte, trata de licitação ou contrato?** ____ (sim / não)

---
