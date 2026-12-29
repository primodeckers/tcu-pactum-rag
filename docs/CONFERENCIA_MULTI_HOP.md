# Conferência dos `multi_hop` da prata (14 pares)

Roteiro gerado pelo `scripts/preparar_conferencia_prata.py`. Cada par foi gerado por um LLM a partir do
**enunciado de origem** e aceito só pelo juiz Opus, sem humano. A conferência é contra esse enunciado:

- a pergunta é clara e o enunciado a responde;
- cada afirmação da resposta de referência está no enunciado (nada de tese trocada, invertida ou inventada);
- os acórdãos de suporte são os que sustentam a resposta (e não falta nenhum);
- no `multi_hop`, a resposta precisa juntar mesmo os dois acórdãos.

**Suporte nos 30** mostra a posição de cada acórdão de suporte na busca de produção (ou `fora`). Não é motivo para rejeitar o par: aparece no Recall.

Decisão: **manter** (ouro como está), **editar** (escrever a resposta final e, se preciso, a pergunta) ou **rejeitar**. Quem assina é o revisor.

## multi_hop-006

**Pergunta:** Em caso de emergência que exige a contratação direta, qual a limitação quanto ao objeto da contratação e quais requisitos devem ser observados em relação à empresa contratada?

**Resposta de referência:** O objeto da contratação direta por emergência deve ser estritamente voltado ao afastamento de riscos urgentes (Acórdão 1340/2024-Plenário). Além disso, a empresa contratada deve ter objeto social compatível com o fornecimento realizado, evitando irregularidades previstas na Lei 8.666/1993 (Acórdão 1760/2021-Plenário).

**Acórdãos de suporte (posição na busca):** 1340/2024-Plenário (7); 1760/2021-Plenário (fora)

**Opus:** aceita (nota 8). Pergunta clara combinando dois aspectos de contratação emergencial, resposta coerente citando limitação do objeto e requisito da empresa, com acórdãos de suporte adequados ao tipo multi_hop.

**Enunciado de origem** (1340/2024-Plenário, Dispensa de licitação):

> O objeto da contratação direta fundamentada em dispensa de licitação por emergência não pode extrapolar a finalidade estrita de afastar os riscos urgentes (art. 75, inciso VIII, da Lei 14.133/2021 ).

Excerto do voto: Proposta de Deliberação: Trata-se de representação formulada pela então Secretaria de Controle Externo de Aquisições Logísticas - Selog a respeito de possíveis irregularidades ocorridas na Superintendência Estadual do Ministério da Saúde no Rio de Janeiro (SEMS/RJ) relacionadas a três contratações emergenciais firmadas por meio de dispensa de licitação. 2. A primeira contratação tinha por objeto a prestação de serviços de apoio administrativo à SEMS/RJ (Dispensa de Licitação 9/2020 - contrato 13/2020 - valor total de R$ 1,7 milhão), a segunda, a prestação de serviços de reparos, consertos, revisões, pinturas, entre outras necessidades urgentes, para conservação do prédio situado na rua México, 128 - Centro - Rio de Janeiro/RJ (Dispensa de Licitação 10/2020 - contrato 395/2020 - valor total de R$ 19,9 milhões). Por sua vez, o objeto da terceira contratação emergencial consistia na presta…

**Enunciado de origem** (1760/2021-Plenário, Dispensa de licitação):

> Nas dispensas de licitação fundadas no art. 4º da Lei 13.979/2020 , é irregular a contratação de empresa para realização de fornecimento estranho e incompatível com o seu objeto social, por afronta aos arts. 26, parágrafo único, inciso II, 28, inciso III, e 29, inciso II, todos da Lei 8.666/1993 .

Excerto do voto: Voto: Trata-se de denúncia noticiando possíveis irregularidades no processo de Dispensa de Licitação 16/2020, promovida pela Secretaria de Estado da Saúde do Distrito Federal - SES/DF para aquisição emergencial de 100.000 unidades de teste rápido para detecção da Covid-19 (teste rápido para detecção qualitativa específica de IgG e IgM), realizada com fundamento no art. 4º da Lei 13.979/2020. [...] 5.Consoante exposto na instrução preliminar, foram apurados os seguintes indícios de irregularidade na contratação em tela: [...] c) incompatibilidade do objeto social da empresa contratada para prestar serviços ou comercializar instrumentos e/ou materiais para uso médico, cirúrgico, hospitalar e laboratorial, inclusive testes rápidos para detecção da Covid-19, considerando que a pessoa jurídica em questão tem como atividade empresarial o comércio de brinquedos temáticos, conforme explicitado…

Decisão: ____  Observação: ____

## multi_hop-007

**Pergunta:** É possível utilizar critérios técnicos objetivos com pontuação no credenciamento de peritos, mesmo que o custo do serviço seja arcado por particulares, como importadores e exportadores?

**Resposta de referência:** Sim, pois a utilização de critérios técnicos objetivos com pontuação não viola o princípio da isonomia, conforme o Acórdão 533/2022-Plenário. Além disso, o credenciamento de peritos pode ser realizado mediante norma interna do órgão, desde que compatível com a Lei 14.133/2021, mesmo que o custo seja arcado por particulares, conforme o Acórdão 2192/2025-Plenário.

**Acórdãos de suporte (posição na busca):** 533/2022-Plenário (1); 2192/2025-Plenário (2)

**Opus:** aceita (nota 8). Pergunta multi_hop válida combinando dois acórdãos distintos sobre credenciamento com critérios técnicos e custeio por particulares

**Enunciado de origem** (533/2022-Plenário, Inexigibilidade de licitação):

> Não viola o princípio da isonomia a utilização de critérios técnicos objetivos, mediante pontuação, para definir preferência em contratações decorrentes de credenciamento.

Excerto do voto: Voto: Trata-se de representações formuladas [representantes] (peças 3 a 5), nos termos do art. 113, § 1º, da Lei 8.666/1993, a noticiar supostas irregularidades vinculadas ao procedimento versado no Edital 2013/16655, sob a responsabilidade do Banco do Brasil S/A (BB), voltado ao credenciamento de sociedades de advogados para prestação de serviços advocatícios e técnicos de natureza jurídica. [...] 28. Na fase de instrução, a unidade técnica suscitou questionamento adicional, acerca da utilização de pontuação para fins de distinção classificatória entre as empresas credenciadas, identificada no item 4.9 do Edital 2013/16655. " 4.9 - O credenciamento não implica contratação, nem confere às sociedades de advogados direito subjetivo à exclusividade na prestação de serviços, assim como a contratação não implica pagamento de qualquer importância a título tão somente de contratação. Havendo c…

**Enunciado de origem** (2192/2025-Plenário, Inexigibilidade de licitação):

> O credenciamento de peritos realizado pela Receita Federal, regido por norma interna do órgão, deve guardar compatibilidade com as disposições da Lei 14.133/2021 , ainda que o serviço de perícia seja custeado diretamente por agentes privados (importadores e exportadores). O fato de o ônus financeiro ser transferido ao particular interessado na liberação da mercadoria não descaracteriza a natureza pública da contratação ou afasta a incidência dos princípios e das regras que vinculam a Administração.

Excerto do voto: Voto: Trata-se de representação, com pedido de adoção de medida cautelar, a respeito de possíveis irregularidades ocorridas no edital de seleção de peritos ALF/PGA 1/2023 (peça 4), sob a responsabilidade da Alfândega da Receita Federal do Brasil no Porto de Paranaguá/PR (ALF/PGA), cujo objeto é o credenciamento, como peritos autônomos, de profissionais legalmente habilitados ao exercício de sua formação, para prestar assistência técnica à unidade no Porto de Paranaguá/PR, sendo o procedimento regido pela Instrução Normativa RFB 2.086/2022. 2. O representante indica ter sido desclassificado no resultado preliminar, com base no item 6.1.9 do edital 1/2023, em decorrência de não ter apresentado duas certidões negativas. Informa que teve seu recurso negado, com fundamento que, ao se inscrever no referido certame, o candidato se submete automaticamente às regras editalícias, e ao descumprir…

Decisão: ____  Observação: ____

## multi_hop-010

**Pergunta:** Como deve ser tratada a revisão do estudo técnico preliminar (ETP) durante a fase interna da licitação, e quais cuidados devem ser tomados na definição dos requisitos da contratação no termo de referência?

**Resposta de referência:** A revisão do ETP durante a fase interna da licitação é permitida, desde que as alterações sejam refletidas nos demais artefatos de planejamento, conforme o Acórdão 1532/2026-Plenário. Já a definição dos requisitos no termo de referência deve manter fidelidade às reais características do objeto licitado, evitando exigências incompatíveis, conforme orienta o Acórdão 2666/2025-Plenário.

**Acórdãos de suporte (posição na busca):** 1532/2026-Plenário (1); 2666/2025-Plenário (fora)

**Opus:** aceita (nota 8). Pergunta multi_hop clara combinando dois temas distintos, resposta fiel aos acórdãos indicados sem extrapolação

**Enunciado de origem** (1532/2026-Plenário, Projeto básico):

> O estudo técnico preliminar (ETP), por constituir a primeira etapa do planejamento da contratação (art. 6º, inciso XX, da Lei 14.133/2021 ), deve ser concluído e aprovado antes da elaboração do termo de referência ou do projeto básico, os quais pressupõem a definição prévia da viabilidade da contratação, admitindo-se a revisão do ETP durante a fase interna da licitação em razão do amadurecimento da solução, dos resultados das pesquisas de mercado ou de ajustes na modelagem contratual, hipótese em que as alterações devem ser refletidas nos demais artefatos de planejamento.

Excerto do voto: Voto: Trago à apreciação deste Plenário o sétimo acompanhamento anual realizado sobre as aquisições de bens e serviços na área de tecnologia da informação (TI) promovidas por órgãos e entidades da Administração Pública Federal. 2. Este trabalho decorre do Acórdão 316/2025-Plenário , de minha relatoria, e foi conduzido pela Unidade de Auditoria Especializada em Tecnologia da Informação (AudTI) no período de 6/3/2025 a 6/3/2026, com o objetivo de efetuar o controle de maneira sistêmica e tempestiva, de mitigar a possibilidade de desperdício de recursos públicos e de fortalecer a expectativa de controle nas contratações de TI da Administração Pública Federal. [...] III - Momento de divulgação do Estudo Técnico Preliminar 67. Passo a tratar do quarto e último achado de auditoria: fragilidades na publicidade do Estudo Técnico Preliminar (ETP). Como já ressaltado nesta deliberação, o ETP ocup…

**Enunciado de origem** (2666/2025-Plenário, Projeto básico):

> A definição dos "requisitos da contratação" no termo de referência (art. 6º, inciso XXIII, alínea d, da Lei 14.133/2021 ) deve manter fidelidade às reais características do objeto pretendido, de modo a evitar a inclusão de exigências incompatíveis com a real natureza dos serviços licitados, a exemplo da existência de informações no termo de referência indicando que um contrato de serviços continuados de engenharia abrange gestão de projetos de grande porte.

Excerto do voto: Sumário: A definição dos "requisitos da contratação" nos termos de referência, em conformidade com o art. 6º, inciso XXIII, alínea "d", da Lei 14.133/2021, deve manter rigorosa fidelidade às reais características do objeto pretendido, de modo a evitar a inclusão de exigências incompatíveis com a real natureza dos serviços licitados. Voto: Trata-se de pedido de reexame interposto pela Advocacia-Geral da União, no interesse da Secretaria de Administração da Secretaria Executiva da Casa Civil da Presidência da República, contra o Acórdão 1.170/2025-TCU-Plenário (relator: Ministro Jhonatan de Jesus), que considerou parcialmente procedente a denúncia versada nestes autos e, entre outras deliberações, emitiu o seguinte comando ora questionado pela recorrente: " 9.3. determinar à Secretaria de Administração da Presidência da República que não prorrogue o contrato decorrente do Pregão Eletrônic…

Decisão: ____  Observação: ____

## multi_hop-011

**Pergunta:** Como é calculado o superfaturamento em casos de contratações de obras complexas ou serviços de elevada especificidade, quando há atuação de cartel, e em quais situações essa metodologia não é aplicável?

**Resposta de referência:** Em contratações de obras complexas ou serviços de elevada especificidade, com atuação de cartel, o superfaturamento pode ser calculado pela diferença entre o preço praticado no ambiente cartelizado e o preço que seria praticado em ambiente competitivo, usando técnicas de econometria e análise de regressão (Acórdão 1866/2024-Plenário). Essa metodologia não se aplica a compras, pois cada bem adquirido constitui objeto próprio, devendo o fornecedor obedecer ao preço de mercado (Acórdão 378/2023-Plenário).

**Acórdãos de suporte (posição na busca):** 378/2023-Plenário (fora); 1866/2024-Plenário (4)

**Opus:** aceita (nota 8). Pergunta multi_hop clara, resposta integra corretamente os dois acórdãos indicados, distinguindo metodologia para obras/serviços complexos e sua inaplicabilidade a compras.

**Enunciado de origem** (378/2023-Plenário, Superfaturamento):

> A compensação de itens pagos com valores maiores do que os de referência da contratação com outros pagos com valores inferiores, para fins de apuração de superfaturamento, aplica-se a obras e serviços, em que se desmembra o objeto para fins de orçamentação, sendo inaplicável a compras, pois, nestes casos, a aquisição de cada bem constitui objeto próprio, devendo o fornecedor obedecer, para cada um deles, ao preço de mercado (art. 43, inciso IV, da Lei 8.666/1993 ).

Excerto do voto: Voto: Conforme consignado no Relatório precedente, tratam os autos de Tomada de Contas Especial (TCE), ora em fase de Recursos de Reconsideração interpostos pela [empresa] (peças 57-62) e pelo Sr. [responsável 1] (peça 64) contra o Acórdão 1.372/2019 proferido pelo Plenário deste Tribunal de Contas da União (TCU) sob a relatoria do eminente Ministro Benjamin Zymler (peça 41). 2. A deliberação recorrida apresenta o seguinte teor: "[...] 9.2. julgar irregulares as contas dos srs. [responsável 2] e [responsável 1] e da [empresa] , condenando-os, solidariamente, ao pagamento das quantias abaixo relacionadas, com a incidência dos devidos encargos legais, calculados a partir das datas correspondentes até o efetivo recolhimento, na forma da legislação em vigor, nos termos dos arts. 1º, inciso I, 16, inciso III, alínea 'c', 19 e 23, inciso III, da Lei 8.443/1992: [...]" 3. Esse desfecho process…

**Enunciado de origem** (1866/2024-Plenário, Superfaturamento):

> Caracterizada a atuação de cartel em contratação pública envolvendo obras complexas ou serviços de elevada especificidade, e não sendo possível a quantificação do prejuízo ao erário pelos métodos tradicionais, este pode ser avaliado pela diferença entre o preço praticado no ambiente cartelizado e o preço que seria praticado em ambiente competitivo, estimada mediante utilização de técnicas de econometria e de análise de regressão consagradas internacionalmente. Nesse caso, o dano apurado é uma perda econômica decorrente da redução do desconto na licitação, oriunda da atuação cartelizada de licitantes.

Excerto do voto: Voto: Cuidam os autos de tomada de contas especial (TCE) constituída em atendimento ao subitem 9.4.6 do Acórdão 2.005/2017-Plenário , com o objetivo de apurar o indício de dano ao Erário ocasionado por suposta atuação do cartel de empreiteiras relativamente ao Contrato 0800.0029655.07.2 (EPC-1 - Unidades de Tratamento de Diesel, Geração de Hidrogênio e Retificação de Águas Ácidas) das obras de Modernização e Adequação do Sistema de Produção da Refinaria do Vale do Paraíba (Revap), em São José dos Campos/SP, bem como pelo atraso na disponibilização de documentos, informações e equipamentos de fornecimento da Petrobras à empresa contratada, que motivou a celebração do 15º termo de aditamento daquele ajuste. 2. Nesta etapa processual, são examinadas as alegações de defesa apresentadas pelos responsáveis. 3. O referido ajuste foi pactuado em 13/2/2007 entre a Petróleo Brasileiro S.A. (Petro…

Decisão: ____  Observação: ____

## multi_hop-012

**Pergunta:** Em que situação é permitida a abertura do sigilo do custo estimado da contratação em licitações regidas pela Lei 14.133/2021, e quais são as implicações de não justificar adequadamente o uso do orçamento sigiloso?

**Resposta de referência:** A abertura do sigilo do custo estimado é permitida após a fase de lances, quando as propostas permanecerem acima dos de referência, desde que ocorra em ato público com justificativa adequada (Acórdão 2190/2024-Plenário). Já o uso do orçamento sigiloso sem justificativa que demonstre vantajosidade para o procedimento de contratação é considerado irregular (Acórdão 1635/2026-Plenário).

**Acórdãos de suporte (posição na busca):** 2190/2024-Plenário (8); 1635/2026-Plenário (3)

**Opus:** aceita (nota 8). Pergunta clara multi_hop combinando dois acórdãos sobre sigilo de orçamento; resposta coerente com os enunciados de origem sobre abertura após fase de lances e necessidade de justificativa

**Enunciado de origem** (2190/2024-Plenário, Pregão):

> Nas licitações regidas pela Lei 14.133/2021 , deve ser permitida a abertura do sigilo do custo estimado da contratação após a fase de lances, quando as propostas permanecerem com preços acima dos de referência, desde que em ato público e com a devida justificativa, de modo a tornar a fase de negociação de preços com os licitantes mais efetiva e evitar a ocorrência de tratamento não isonômico.

Excerto do voto: Relatório: Adoto como relatório a derradeira instrução lavrada por auditor da Unidade de Auditoria Especializada em Contratações (peça 13), a qual contou com a anuência do corpo diretivo da sua unidade (peças 14 e 15): " 1. Trata-se de representação a respeito de possíveis irregularidades ocorridas no Pregão Eletrônico 90005/2024, sob a responsabilidade do Centro de Intendência Tecnológico da Marinha em São Paulo, com valor estimado não divulgado, cujo objeto é a contratação de sistema para gerenciamento de ciclo de vida de produto (PLM) para desenvolvimento de meios navais complexos, incluindo implantação, configuração, migração de dados, assistência técnica, treinamento dos usuários, atualizações e evoluções (peça 3, p. 1), com critério de julgamento menor preço por grupo. 2. Seguem abaixo informações adicionais sobre o certame: a) Situação: aguardando adjudicação. b) Valor ofertado d…

**Enunciado de origem** (1635/2026-Plenário, Pregão):

> É irregular a utilização de orçamento sigiloso (art. 24 da Lei 14.133/2021 ) sem justificativa adequada que indique a vantajosidade para o procedimento de contratação.

Excerto do voto: Voto: Aprecio representação a respeito de possíveis irregularidades no Pregão Eletrônico 90092/2025, promovido pela Secretaria da Saúde Pública do Estado do Rio Grande do Norte (Sesap/RN), com vistas ao registro de preços para aquisição de órteses e próteses destinadas ao Centro Estadual de Reabilitação e Atenção Ambulatorial Especializada (Cerae). 2. As irregularidades noticiadas envolveram, em síntese, exigências indevidas de habilitação, possível sobrepreço dos itens licitados, utilização de orçamento sigiloso sem justificativa adequada e alegado direcionamento. 3. O certame, regido pela Lei 14.133/2021, encontrava-se, até a análise realizada pela unidade instrutora, em fase anterior à da contratação, sem adjudicação definitiva nem assinatura de contrato. [...] 5. Após a análise das manifestações da unidade jurisdicionada e dos elementos trazidos aos autos pela empresa [vencedora], a…

Decisão: ____  Observação: ____

## multi_hop-015

**Pergunta:** Qual é a condição necessária para que o pagamento antecipado em contratos possa ser realizado de forma regular, segundo os acórdãos do TCU?

**Resposta de referência:** O pagamento antecipado deve ser precedido de justificativa prévia e de garantias adequadas, conforme estabelecido no Acórdão 2518/2022-Plenário. Além disso, é necessário que haja exigência específica e suficiente, como seguros ou garantias, para autorizar tais antecipações, conforme determinado no Acórdão 1302/2023-Plenário.

**Acórdãos de suporte (posição na busca):** 2518/2022-Plenário (fora); 1302/2023-Plenário (5)

**Opus:** aceita (nota 8). Pergunta clara sobre pagamento antecipado, resposta coerente exigindo justificativa e garantias, com dois acórdãos de suporte adequados ao tipo multi_hop.

**Enunciado de origem** (2518/2022-Plenário, Pagamento antecipado):

> É irregular a realização, sem a justificativa prévia e sem as devidas garantias, de pagamento antecipado, por contrariar o art. 62 da Lei 4.320/1964 .

Excerto do voto: Relatório: Adoto como relatório excertos da instrução elaborada no âmbito da Secretaria de Controle Externo de Aquisições Logísticas - Selog, que contou com a anuência do diretor da subunidade (peças 201/202): " 1. Trata-se de acompanhamento das aquisições públicas voltadas ao enfrentamento da Covid-19, exceto as efetuadas pelo Ministério da Saúde, realizado a partir de informações captadas no Diário Oficial da União, Ouvidoria, editais e contratos publicados em sites de órgãos governamentais. 2. No TC 016.867/2020-3 , a Secretaria de Controle Externo de Aquisições Logísticas - Selog noticiou situações com risco de irregularidades que poderiam requerer atuação imediata do Tribunal e submeteu proposta de encaminhamento à relatora, relativa à abertura de representações (peça 206 dos referidos autos). [...] F.1. Exame da audiência realizada: Razões de justificativa apresentadas por [ omiss…

**Enunciado de origem** (1302/2023-Plenário, Pagamento antecipado):

> A falta de exigência específica e suficiente, na forma de seguros ou garantias, para autorização de antecipações de pagamento previstas contratualmente afronta o disposto no art. 38 do Decreto 93.872/1986 ; nos arts. 40, inciso XIV, alínea d, e 65, inciso II, alínea c, da Lei 8.666/1993 ; e nos arts. 31, § 1º, inciso II, alínea d, e 81, inciso V, da Lei 13.303/2016 (Lei das Estatais).

Excerto do voto: Voto: Trata-se de tomada de contas especial instaurada pela Companhia Hidro Elétrica do São Francisco (Chesf), em razão da impugnação parcial de despesas do Contrato CTNI 90.2010.9080, celebrado com o [consórcio], formado pelas [empresas 1, 2 e 3] para implantação da Central de Geração Eólica Casa Nova (CGE Casa Nova), no Estado da Bahia. 2. O Contrato CTNI 90.2010.9080 foi firmado entre a Chesf e o [consórcio], no valor inicial de R$ 635.476.717,50, dos quais a empresa líder [empresa 1], subsidiária da multinacional [ omissis ], respondia por 85% do valor, R$ 540.000.000,00. 3. A execução do empreendimento foi prejudicada pela situação da [empresa 1], líder do Consórcio, que entrou em processo de falência, posteriormente convertido em recuperação judicial. Tal fato, aliado aos atrasos identificados na obra, levou a Chesf a concluir pela inviabilidade da conclusão do objeto do ajuste pe…

Decisão: ____  Observação: ____

## multi_hop-018

**Pergunta:** É possível exigir o capital social integralizado mínimo como condição de habilitação econômico-financeira em licitações? E como deve ser tratada a participação de empresas em recuperação judicial ou extrajudicial?

**Resposta de referência:** Não é possível exigir o capital social integralizado mínimo, conforme o Acórdão 610/2025-Plenário, pois essa exigência extrapola a lei e restringe a competitividade. Já a participação de empresas em recuperação judicial ou extrajudicial não é impedida, desde que demonstrem capacidade econômico-financeira, conforme o Acórdão 1697/2023-Plenário.

**Acórdãos de suporte (posição na busca):** 1697/2023-Plenário (4); 610/2025-Plenário (fora)

**Opus:** aceita (nota 8). Pergunta multi_hop clara combinando dois temas distintos de habilitação econômico-financeira, resposta fiel aos acórdãos indicados sem extrapolação.

**Enunciado de origem** (1697/2023-Plenário, Qualificação econômico-financeira):

> A circunstância de a empresa licitante se encontrar em recuperação judicial ou extrajudicial não pode ser impeditiva para a sua participação em licitação, desde que demonstre capacidade econômico-financeira para a execução do contrato.

Excerto do voto: Sumário: 2. A circunstância de a empresa licitante se encontrar em recuperação judicial ou extrajudicial não pode ser impeditiva para a sua participação em licitação, desde que demonstre capacidade econômico-financeira para a execução do contrato. Voto: Em julgamento, representação formulada, nos termos do art. 113, §1°, da Lei 8.666/1993, pela empresa [representante] contra o Pregão Eletrônico 121/2022, conduzido pela Secretaria de Estado de Saúde do Distrito Federal (SES/DF), tendo por objeto a contratação de "prestação de serviços de limpeza, higienização, conservação, asseio e desinfecção hospitalar nas unidades da SES/DF". 2.A representante alega, em síntese, as seguintes irregularidades: [...] e) impedimento de participação de empresas em recuperação judicial ou em processos de fusão/cisão/incorporação; [...] 3.Em concordância com a proposta preliminar da unidade técnica, conheci…

**Enunciado de origem** (610/2025-Plenário, Qualificação econômico-financeira):

> É indevida a exigência, como condição de habilitação econômico-financeira, de capital social integralizado mínimo, por extrapolar o comando contido no art. 69, § 4º, da Lei 14.133/2021 , o qual prevê tão somente a exigência de capital social mínimo ou de patrimônio líquido mínimo, além de restringir desnecessariamente a competitividade do certame.

Excerto do voto: Relatório: Adoto como relatório a instrução da Unidade de Auditoria Especializada em Contratações (AudContratações), lançada à peça 55, cujas conclusões e encaminhamentos foram endossados pelo corpo dirigente da unidade (peças (56-57): " Trata-se de denúncia a respeito de possíveis irregularidades ocorridas no Contrato 200/2023 e no Pregão Eletrônico 98/2023, sob a responsabilidade de Prefeitura Municipal de Juazeiro/BA, com valor estimado de R$ 39.464.860,00, cujo objeto é o Registro de Preços para futura e eventual contratação de empresa para prestação de serviços de nutrição e alimentação escolar (fornecimento de merenda escolar). 2. O Contrato 200/2023, celebrado em 16/2/2023, no valor de R$ 7.589.328,00, que teve sua vigência encerrada em 16/2/2024 (peça 3, p. 1-10). 3. O PE 98/2023 foi homologado em 1º/5/2024, no valor de R$ 34.869.548,00 (peça 14, p. 33-34). Já houve assinatura d…

Decisão: ____  Observação: ____

## multi_hop-022

**Pergunta:** Como deve ser feita a análise de economicidade em contratos de obras públicas de infraestrutura ferroviária, quando não há correspondência direta no Sicro ou no Sinapi?

**Resposta de referência:** A análise de economicidade pode ser realizada com a conjugação de composições do Sicro e do Sinapi, desde que adaptadas às peculiaridades do caso concreto (Acórdão 619/2024-Plenário). Para obras de infraestrutura ferroviária, os valores do Sicro também podem ser utilizados para o BDI e custos unitários, devido à similaridade com empreendimentos rodoviários (Acórdão 1735/2026-Plenário).

**Acórdãos de suporte (posição na busca):** 619/2024-Plenário (fora); 1735/2026-Plenário (fora)

**Opus:** aceita (nota 8). Pergunta multi_hop válida combinando dois acórdãos sobre metodologia de análise de economicidade em obras ferroviárias sem correspondência direta nos sistemas de referência

**Enunciado de origem** (619/2024-Plenário, Obras e serviços de engenharia):

> Para serviços sem correspondência direta no Sistema de Custos Referenciais de Obras (Sicro) ou no Sistema Nacional de Pesquisa de Custos e Índices da Construção Civil (Sinapi), é possível a conjugação de composições desses sistemas para análise de economicidade de contrato de obra pública, desde que devidamente adaptados às peculiaridades de cada caso concreto.

Excerto do voto: Sumário: 2. Considera-se possível a adaptação de composições de custos dos sistemas oficiais de referência, desde que devidamente justificada e para fazer frente a eventuais peculiaridades do empreendimento. 3. Não há vedação legal ao uso simultâneo de diferentes sistemas de custos, especialmente fontes oficiais como o Sicro e o Sinapi, bastando que a composição de referência seja compatível com as condições de execução da obra e as especificações de projeto. Voto: Trata-se de auditoria realizada, no âmbito do Fiscobras 2018, com o objetivo de fiscalizar as obras de implantação do Corredor de Transporte Público Leste‑Oeste em São Bernardo do Campo, no estado de São Paulo, por instrumentos firmados entre o Ministério das Cidades (MCid) e a municipalidade, tendo como interveniente a Caixa Econômica Federal (Caixa). 2. As obras relativas ao corredor de ônibus visavam facilitar o deslocamen…

**Enunciado de origem** (1735/2026-Plenário, Obras e serviços de engenharia):

> Para análise de superfaturamento por preços excessivos em obras de infraestrutura ferroviária, é válida a adoção dos valores informados no Sistema de Custos Rodoviários (Sicro) para o BDI e para os custos unitários de serviços e respectivos insumos, dada a similaridade dos empreendimentos.

Excerto do voto: Voto: Cuidam os autos de Tomada de Contas Especial (TCE) instaurada em cumprimento ao subitem 9.2 do Acórdão 1.884/2014-TCU-Plenário , relatado pelo Ministro-Substituto Augusto Sherman Cavalcanti, com acréscimos advindos dos Acórdãos 2.497/2014 e 3.183/2016, ambos do Plenário, com o objetivo de apurar indícios de superfaturamento no Contrato 35/2007, celebrado entre a Valec Engenharia, Construções e Ferrovias S.A. (atual Infra S.A.) e a [contratada]. 2. O ajuste, oriundo da Concorrência 1/2007, teve por objeto a execução de obras de infraestrutura e superestrutura ferroviária no Lote 12 da Ferrovia Norte-Sul (FNS), no estado do Tocantins. 3. Conforme historiado pela Unidade de Auditoria Especializada em Infraestrutura Portuária e Ferroviária (AudPortoFerrovia), os achados que deram ensejo a esta TCE advieram de fiscalizações realizadas no âmbito do Fiscobras (anos de 2008, 2009 e 2011)…

Decisão: ____  Observação: ____

## multi_hop-024

**Pergunta:** Como deve ser realizada a pesquisa de preços em uma licitação para aquisição de bens de alto valor da área da saúde, com pagamento parcelado, de modo a garantir conformidade com a Lei 14.133/2021?

**Resposta de referência:** A pesquisa de preços deve considerar os preços praticados por outros órgãos públicos em contratações similares, elaborando uma 'cesta de preços', e justificar a seleção dos fornecedores, conforme o Acórdão 1712/2025-Plenário. No caso de pagamento parcelado, a pesquisa deve se referir a preços à vista, afastando o embutimento de encargos financeiros, conforme o Acórdão 318/2026-Plenário.

**Acórdãos de suporte (posição na busca):** 1712/2025-Plenário (3); 318/2026-Plenário (1)

**Opus:** aceita (nota 8). Pergunta multi_hop válida combinando dois acórdãos distintos sobre pesquisa de preços, resposta fiel aos enunciados de origem

**Enunciado de origem** (1712/2025-Plenário, Orçamento estimativo):

> A pesquisa de preços para aquisição de bens e contratação de serviços em geral realizada apenas por consulta direta a fornecedores, desconsiderando os preços praticados por outros órgãos públicos em contratações similares, sem a elaboração de uma "cesta de preços", e ainda sem justificativa para a seleção dos fornecedores, desrespeita os arts. 23, § 1º, inciso IV, e 82, § 5º, inciso I, da Lei 14.133/2021 .

Excerto do voto: Relatório: Trata-se de representação, com pedido de medida cautelar, formulado pela empresa [representante] acerca de possíveis irregularidades no Pregão Eletrônico para Registro de Preços 92500/2024, promovido pelo Instituto Federal de Educação, Ciência e Tecnologia de São Paulo (IFSP) para aquisição de mobiliário geral. 2. Transcrevo, com ajustes de forma, a instrução elaborada pela Unidade de Auditoria Especializada em Contratações (AudContratações) à peça 117: "[...] I.1.Exame das oitivas realizadas: [...] Irregularidade 4: relevantes indícios de fraude à pesquisa de preços, por meio de combinação com as empresas indicadas para apresentação de cotações de preços forjadas Fundamento legal ou jurisprudencial : art. 23 e art. 82, § 5º, inciso I, ambos da Lei 14.133/2021; art. 337-I do Decreto-Lei 2.848/1940 (Código Penal); e art. 5º, inc. IV, alínea 'b', da Lei 12.846/2013 (Lei Anticor…

**Enunciado de origem** (318/2026-Plenário, Orçamento estimativo):

> Na aquisição de bens de alto valor da área da saúde, com pagamento parcelado após a sua entrega, o processo licitatório concorrencial não é suficiente para comprovar que o preço total parcelado é idêntico ao da proposta à vista e que não há "aquisição financiada de bens", uma vez que o art. 23 da Lei 14.133/2021 exige pesquisa de preços que fundamente o valor estimado da contratação e, no caso de pagamento parcelado, a pesquisa deve-se referir a preços à vista, de modo a afastar o embutimento de encargos financeiros.

Excerto do voto: Relatório: Adoto, como relatório, com ajustes de forma, a instrução elaborada na Unidade de Auditoria Especializada em Contratações (AudContratações), que foi acolhida pelo seu dirigente (peças 4-5): " 1. Trata-se de Consulta formulada mediante o Ofício 4868/2025/SERED/DATDOF/CGTEC/GM/MS (peça 3), de 5/12/2025, por meio do qual o Exmo. Senhor Alexandre Rocha Santos Padilha, Ministro de Estado da Saúde, consulta sobre as diretrizes para o pagamento parcelado de bens e serviços com entrega imediata, na área da saúde, sem caracterização de operação de crédito. [...] 6. Desse modo, passa-se a analisar cada questionamento, reproduzidos a partir da peça 3 destes autos. Ressalte-se que as perguntas foram apresentadas de forma alfabética no documento de consulta encaminhado pelo Ministério da Saúde, no entanto, para facilitar a referência, optou-se por apresentar as questões em ordem numérica,…

Decisão: ____  Observação: ____

## multi_hop-027

**Pergunta:** Qual é a orientação do TCU sobre a análise das intenções de recurso no pregão, quanto ao exame do mérito do pedido?

**Resposta de referência:** O TCU orienta que, no pregão, eletrônico ou presencial, o juízo de admissibilidade das intenções de recurso deve avaliar apenas os pressupostos recursais (sucumbência, tempestividade, legitimidade, interesse e motivação), e não o mérito do pedido. Essa orientação é reforçada tanto pelo Acórdão 2435/2021-Plenário quanto pelo Acórdão 721/2023-Primeira Câmara, os quais destacam que a denegação fundada em exame prévio do mérito constitui irregularidade.

**Acórdãos de suporte (posição na busca):** 2435/2021-Plenário (3); 721/2023-Primeira Câmara (fora)

**Opus:** aceita (nota 9). Pergunta clara, resposta fiel aos acórdãos sobre admissibilidade de recursos no pregão, multi_hop adequado combinando duas fontes

**Enunciado de origem** (2435/2021-Plenário, Pregão):

> No pregão, eletrônico ou presencial, o juízo de admissibilidade das intenções de recurso deve avaliar tão somente a presença dos pressupostos recursais (sucumbência, tempestividade, legitimidade, interesse e motivação), constituindo irregularidade a denegação fundada em exame prévio do mérito do pedido.

Excerto do voto: Voto: 2. Conforme assentado no relatório precedente, trata-se de representação, com pedido de medida cautelar, formulada por [empresa 1], em razão de supostas irregularidades no Pregão Eletrônico 17/2021, promovido pelo Distrito Sanitário Especial Indígena Alto Purus/AC - Dsei/ARP, tendo por objeto serviços de coleta, transporte e tratamento e destino final de resíduos sólidos dos Grupos "A" (Biológicos / Infectantes), "B" (Químicos) e "E" (Perfuro cortantes), provenientes das atividades de saúde, para atender ao Dsei Alto Rio Purus/AC em toda sua jurisdição. 3. Valor homologado: R$ 83.653,60. Data da homologação: 9/9/2021. Adjudicatárias: [empresa 1] (item 1 - local de execução contratual: sede do Dsei ARP, no município de Rio Branco/AC) e [empresa 2] (item 2 - local de execução contratual: Santa Rosa do Purus/AC). 4. A representante, que logrou ser adjudicatária do item 1 do pregão, a…

**Enunciado de origem** (721/2023-Primeira Câmara, Pregão):

> No pregão, eletrônico ou presencial, o juízo de admissibilidade das intenções de recurso deve avaliar tão somente a presença dos pressupostos recursais (sucumbência, tempestividade, legitimidade, interesse e motivação), constituindo irregularidade a denegação fundada em exame prévio do mérito do pedido.

Excerto do voto: Relatório: Adoto, como relatório e com os ajustes de forma, instrução cuja proposta foi acolhida pelo escalão dirigente da Unidade de Auditoria Especializada em Contratação: INTRODUÇÃO Trata-se de representação a respeito de possíveis irregularidades ocorridas no Pregão Eletrônico - SRP 4/2022/SALC/CMRJ sob a responsabilidade de Colégio Militar do Rio de Janeiro, com valor estimado de R$ 8.484.056,00, cujo objeto é a eventual aquisição de aparelho de ar-condicionado com instalação, visando atender as demandas das OM pertencentes ao GCALC da 1ª Região Militar. [...] A representante alega, em suma, a ocorrência das seguintes irregularidades: [...] Ademais, a representante diz que, quando a empresa concorrente foi declarada vencedora da licitação, imediatamente, manifestou intenção de recurso, conforme previsão do edital, e mesmo assim seu recurso administrativo na sessão pública foi recha…

Decisão: ____  Observação: ____

## multi_hop-030

**Pergunta:** É possível exigir que os produtos sejam exclusivamente nacionais em uma licitação e utilizar o Comprasnet como sistema de apoio ao processo licitatório, mesmo que o critério de julgamento seja o maior lance?

**Resposta de referência:** A exigência de exclusividade de fabricação nacional é incompatível com a Lei 8.666/1993, conforme Acórdão 7514/2022-Primeira Câmara. Já o uso do Comprasnet para licitações com critério de julgamento por maior lance é inadequado, conforme Acórdão 1900/2023-Plenário, devido às limitações do sistema em relação a descontos e igualdade de lances.

**Acórdãos de suporte (posição na busca):** 7514/2022-Primeira Câmara (3); 1900/2023-Plenário (1)

**Opus:** aceita (nota 8). Pergunta multi_hop válida combinando dois temas distintos com respostas fiéis aos acórdãos indicados

**Enunciado de origem** (7514/2022-Primeira Câmara, Competitividade):

> A exigência de que os produtos ofertados pelos licitantes sejam exclusivamente de fabricação nacional afronta o art. 3º, § 1º, inciso I, da Lei 8.666/1993 .

Excerto do voto: Voto: 2. A representante inicialmente se dirigiu ao Tribunal de Contas de Minas Gerais, relatando possíveis irregularidades ocorridas no Pregão SRP 4/2022, conduzido pelo 4º Depósito de Suprimentos do Exército Brasileiro, localizado em Juiz de Fora/MG, cujo objeto é a aquisição de pneus e baterias, na modalidade Pregão Eletrônico por Sistema de Registro de Preços, com valor estimado de R$ 8.590.423,10. O TC/MG encaminhou a representação a este Tribunal. [...] 4. De maneira sintética, a representante alega que: a) a exigência de fornecimento de produtos de fabricação nacional fere o princípio da isonomia, previsto no art. 3º, § 1º, inciso I, da Lei 8.666/93. A lei não permite a exclusão de produtos estrangeiros de certame licitatório ou o estabelecimento de diferenças em razão da nacionalidade dos licitantes; b) a exigência de que a licitante apresentasse o comprovante de registro do fab…

**Enunciado de origem** (1900/2023-Plenário, Competitividade):

> É inadequado o uso do Comprasnet para licitações cujo critério de julgamento seja o maior lance, pois esse sistema é parametrizado apenas para licitações em que se busca o menor preço, de tal modo que, mesmo que o edital estabeleça que os percentuais de descontos serão considerados percentuais de acréscimos sobre o valor estimado pela Administração, o sistema possui teto de 100% para a concessão de descontos e não aceita que dois ou mais lances sejam iguais (art. 30, §4º, do Decreto 10.024/2019 ). Isso impossibilita a oferta de lances para igualar ou superar a proposta que atingir aquele teto, restringindo assim a competitividade do certame e comprometendo a busca da proposta mais vantajosa.

Excerto do voto: Voto: Trata-se de representação dando conta de irregularidades na condução do Pregão 10/2023, cujo objeto é a cessão de uso de área da União Federal (área: 9.654,15m²), sob a responsabilidade do Grupamento de Apoio de Recife do Comando da Aeronáutica (Comaer) (peça 4, p. 2). 2. O certame adotou sistemática de seleção pelo maior lance , sendo que o valor a ser pago mensalmente no contrato a ser firmado seria o valor mensal estimado (R$ 28.051,82) acrescido do valor porcentual correspondente à proposta vencedora. 3. Utilizou o sistema Comprasnet para a realização do certame. Como esse sistema somente possui funcionalidade para aquisições pela administração pública, foi considerado que o item do sistema denominado "desconto porcentual" de cada proposta significaria o acréscimo porcentual sobre o valor estimado pela administração . Assim, uma proposta que apresentasse o valor de 10%, equiva…

Decisão: ____  Observação: ____

## multi_hop-031

**Pergunta:** Qual é a condição necessária para que a variação cambial possa ser considerada como justificativa para o reequilíbrio econômico-financeiro de um contrato, segundo os acórdãos do TCU?

**Resposta de referência:** A variação cambial só pode ser considerada como justificativa para o reequilíbrio econômico-financeiro se for imprevisível ou tiver consequências incalculáveis, conforme o Acórdão 1148/2022-Plenário. No entanto, a simples variação cambial, mesmo significativa, não é suficiente por si só, como reforçado pelo Acórdão 8032/2023-Primeira Câmara.

**Acórdãos de suporte (posição na busca):** 8032/2023-Primeira Câmara (5); 1148/2022-Plenário (6)

**Opus:** aceita (nota 8). Pergunta clara, resposta coerente integrando dois acórdãos sobre variação cambial e reequilíbrio, tipo multi_hop adequado.

**Enunciado de origem** (8032/2023-Primeira Câmara, Equilíbrio econômico-financeiro):

> A variação da taxa cambial, para mais ou para menos, não pode ser considerada suficiente para, isoladamente, fundamentar a necessidade de reequilíbrio econômico-financeiro do contrato. Para que a variação do câmbio seja considerada um fato apto a ocasionar uma recomposição nos contratos, considerando se tratar de fato previsível, deve culminar consequências incalculáveis (consequências cuja previsão não seja possível pelo gestor médio quando da vinculação contratual), fugir à normalidade, ou seja, à flutuação cambial típica do regime de câmbio flutuante e, sobretudo, acarretar onerosidade excessiva no contrato a ponto de ocasionar um rompimento na equação econômico-financeira, nos termos previstos no art. 65, inciso II, alínea d, da Lei 8.666/1993.

Excerto do voto: Voto: Trata-se de recursos de reconsideração interportos pela empresa [recorrente 1], pelo Sr. [recorrente 2] e pelo Sr. [recorrente 3] contra o Acórdão 4.125/2019-1ª Câmara . 2. Mediante a decisão recorrida, os responsáveis tiveram suas contas consideradas irregulares, com imputação de débito de R$ 1.209.686,34 e aplicação da multa a que se refere o art. 57 da Lei 8.443/1992, no valor de R$ 133.000,00. Tal julgamento proveio de tomada de contas especial instaurada por meio do Acórdão 4.377/2018-1ª Câmara , relativo à representação de autoria da Controladoria-Geral da União (CGU), na qual se noticiou irregularidade no pagamento de indenização contratual, em face de variação cambial ocorrida após a assinatura do contrato, pela Companhia Docas do Estado de São Paulo (Codesp). 3. Em mais detalhes sobre o fato que motivou a abertura do presente processo, a irregularidade diz respeito ao pag…

**Enunciado de origem** (1148/2022-Plenário, Equilíbrio econômico-financeiro):

> A variação cambial, em regime de câmbio flutuante, não pode ser considerada suficiente para, isoladamente, embasar a necessidade de reequilíbrio econômico-financeiro do contrato com fulcro no art. 65, inciso II, alínea d, da Lei 8.666/1993 . Para que a variação do câmbio possa justificar o pagamento de valores à contratada a título de recomposição do equilíbrio econômico-financeiro, faz-se necessário que ela seja imprevisível ou de consequências incalculáveis.

Excerto do voto: Voto: Examino tomada de contas especial instaurada por força do Acórdão 2.107/2018-TCU-Plenário , que determinou a constituição de sete tomadas de contas especiais em decorrência de débitos identificados no curso de auditoria de conformidade (TC 023.262/2017-6 ), realizada na Secretaria Estadual de Saúde do Pará e na Secretaria de Saúde dos municípios de Marituba/PA e de Barcarena/PA, cujo objetivo era avaliar a aquisição de medicamentos por essas secretarias. 2. A presente tomada de contas especial trata dos débitos referentes ao município de Barcarena/PA, especificamente em relação ao achado de auditoria III.8 de que trata o relatório de fiscalização da auditoria de conformidade (peça 17, p. 30-32), cuja responsabilidade foi atribuída solidariamente a [responsável 1], ex-secretário municipal de saúde de Barcarena/PA, [responsável 2], ex-procurador geral do município de Barcarena/PA e…

Decisão: ____  Observação: ____

## multi_hop-034

**Pergunta:** Como deve ser realizada a fiscalização de contratos de aquisição de bens de alto valor na área da saúde, com pagamento parcelado após a entrega, em entidades do Sistema S, considerando a necessidade de controle e segregação de funções?

**Resposta de referência:** A fiscalização deve ser realizada com a segregação de funções entre fiscal técnico e fiscal financeiro, com registros adequados e mecanismos rastreáveis, conforme o Acórdão 318/2026-Plenário. Além disso, as entidades do Sistema S devem designar fiscais com conhecimento adequado sobre o objeto do contrato, anotando todas as ocorrências e informando imediatamente as autoridades competentes em caso de irregularidades, conforme o Acórdão 2717/2022-Plenário.

**Acórdãos de suporte (posição na busca):** 318/2026-Plenário (1); 2717/2022-Plenário (12)

**Opus:** aceita (nota 8). Pergunta multi_hop válida combinando dois acórdãos sobre fiscalização contratual com segregação de funções e designação de fiscais qualificados

**Enunciado de origem** (318/2026-Plenário, Fiscalização):

> Na aquisição de bens de alto valor da área da saúde, com pagamento parcelado após a sua entrega, não há alteração na lógica nem nos requisitos dos registros e controles contábeis, orçamentários, financeiros e patrimoniais, devendo-se observar as mesmas regras aplicáveis a qualquer contratação administrativa, nos termos das normas de contabilidade aplicadas ao setor público (Mcasp) e da legislação vigente, como a Lei 4.320/1964 , além da existência de mecanismos eficientes e rastreáveis de controle e da segregação de funções entre fiscal técnico e fiscal financeiro.

Excerto do voto: Relatório: Adoto, como relatório, com ajustes de forma, a instrução elaborada na Unidade de Auditoria Especializada em Contratações (AudContratações), que foi acolhida pelo seu dirigente (peças 4-5): " 1. Trata-se de Consulta formulada mediante o Ofício 4868/2025/SERED/DATDOF/CGTEC/GM/MS (peça 3), de 5/12/2025, por meio do qual o Exmo. Senhor Alexandre Rocha Santos Padilha, Ministro de Estado da Saúde, consulta sobre as diretrizes para o pagamento parcelado de bens e serviços com entrega imediata, na área da saúde, sem caracterização de operação de crédito. [...] 6. Desse modo, passa-se a analisar cada questionamento, reproduzidos a partir da peça 3 destes autos. Ressalte-se que as perguntas foram apresentadas de forma alfabética no documento de consulta encaminhado pelo Ministério da Saúde, no entanto, para facilitar a referência, optou-se por apresentar as questões em ordem numérica,…

**Enunciado de origem** (2717/2022-Plenário, Fiscalização):

> A ausência de dispositivo nos regulamentos de licitações e contratos das entidades do Sistema S que estabeleça expressamente a obrigação de fiscalizar os ajustes ou que defina as atribuições do fiscal não exime a responsabilidade dessas entidade de designar fiscais com conhecimento adequado sobre o objeto acordado, os quais devem anotar em registro próprio todas as ocorrências relacionadas ao contrato fiscalizado, informando tempestivamente a autoridade competente sempre que observada alguma desconformidade no cumprimento das obrigações avençadas. O regime jurídico administrativo aplicável aos entes do Sistema S, por conta dos recursos públicos que administram, confere a tais entidades o poder-dever de fiscalizar os seus ajustes, que decorre da própria obrigação de licitar.

Excerto do voto: Voto: Preliminarmente, os presentes embargos de declaração devem ser conhecidos, tendo em vista o preenchimento dos requisitos necessários aplicáveis. 2. Trata-se de embargos de declaração opostos pela Sra. [embargante], ex-Gerente de Eventos, e pelo Sr. [ omissis ], na condição de ex-Diretor Regional da Administração Regional do Sesc no Estado do Rio de Janeiro (Sesc/ARRJ) e da Administração Regional do Senac no Estado do Rio de Janeiro (Senac/ARRJ), ao Acórdão 2.471/2022-Plenário , por meio do qual foi apreciada representação noticiando supostas irregularidades ocorridas nas duas entidades, relacionadas aos contratos de prestação de serviços de organização de eventos decorrentes das Concorrências 62.745/2017-Sesc/ARRJ e 725.931/2017-Senac/ARRJ. [...] 5. A sistemática de remuneração das avenças previa que os serviços da própria contratada, sem o envolvimento de terceiros, seriam remune…

Decisão: ____  Observação: ____

## multi_hop-036

**Pergunta:** É possível a admissão de documentos durante as fases de classificação ou habilitação, mesmo que eles sejam apresentados após a abertura da sessão pública, desde que atestem uma condição pré-existente?

**Resposta de referência:** Sim, é lícita a admissão da juntada de documentos durante as fases de classificação ou habilitação, desde que atestem uma condição pré-existente à abertura da sessão pública, conforme os Acórdão 602/2025-Plenário e Acórdão 4523/2026-Primeira Câmara. Essa prática não viola os princípios da isonomia e da igualdade entre as licitantes, conforme previsto no art. 64, inciso I, da Lei 14.133/2021.

**Acórdãos de suporte (posição na busca):** 602/2025-Plenário (3); 4523/2026-Primeira Câmara (fora)

**Opus:** aceita (nota 8). Pergunta clara sobre multi_hop combinando dois acórdãos, resposta coerente com fundamentação legal adequada

**Enunciado de origem** (602/2025-Plenário, Habilitação de licitante):

> É lícita a admissão da juntada de documentos, em atendimento a diligência, durante as fases de classificação ou de habilitação, que venham a atestar condição pré-existente à abertura da sessão pública do certame (art. 64, inciso I, da Lei 14.133/2021 ), sem que isso represente afronta aos princípios da isonomia e da igualdade entre as licitantes.

Excerto do voto: Relatório Trata-se de representação, com pedido de medida cautelar, oferecida por [representante], a respeito de possíveis irregularidades no Pregão Eletrônico 90008/2024, sob a responsabilidade da Subsecretaria de Assuntos Administrativos do Ministério da Educação, que tem por objeto a contratação de empresa especializada em engenharia para a prestação de serviços contínuos de manutenção predial, preventiva, corretiva e preditiva no Ministério da Educação, a serem executados com regime de dedicação exclusiva de mão de obra. 2. A Unidade de Auditoria Especializada em Contratações (AudContratações) instruiu o feito mediante pareceres uniformes insertos às peças 17-18, nos seguintes termos: [...] Análise : 5. Segundo consta no termo de referência (peça 4, p. 1), o serviço se configura como essencial para a integridade e funcionamento das atividades administrativas de forma rotineira e per…

**Enunciado de origem** (4523/2026-Primeira Câmara, Habilitação de licitante):

> É lícita a admissão da juntada de documentos, em atendimento a diligência, durante as fases de classificação ou de habilitação, que venham a atestar condição pré-existente à abertura da sessão pública do certame (art. 64, inciso I, da Lei 14.133/2021 ), sem que isso represente afronta aos princípios da isonomia e da igualdade entre as licitantes.

Excerto do voto: Relatório: Adoto, como relatório, a instrução elaborada pela Unidade de Auditoria Especializada em Contratações (peças 54-55): " INTRODUÇÃO 1. Trata-se de representação a respeito de possíveis irregularidades ocorridas no Pregão Eletrônico (PE) 90002/2025, sob a responsabilidade de Universidade Federal Rural da Amazônia (UFRA), com valor estimado de R$ 12.801.103,86, cujo objeto consiste na contratação de serviços contínuos de manutenção preventiva e corretiva de equipamentos de refrigeração e condicionamento de ar, com aplicação de material e peças de reposição, em item único, para atender às necessidades da Universidade, em seus campi e demais unidades descentralizadas, a serem executados com regime de dedicação exclusiva de mão de obra, conforme condições, quantidades e exigências estabelecidas neste edital e seus anexos (peça 4). 2. O Pregão em análise é regido pela Lei 14.133/2021…

Decisão: ____  Observação: ____
