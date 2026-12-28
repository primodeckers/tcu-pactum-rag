# Golden: pares que faltam revisar

Gerado em 28/12/2026 a partir de `data/golden/golden_v0.jsonl` (126 pares). Quem tem `revisado_por` é **ouro** (51); os outros 75 são **prata**: só o juiz Opus aceitou, sem humano. A meta do plano é cerca de **100 ouro**, então faltam uns **49**.

Ouro hoje: busca direta 16, multi-hop 19, evolução 8, premissa falsa 4, sem respaldo 4.

| Tipo | Prata a revisar | Prioridade |
|---|:---:|---|
| sem_respaldo | 11 | 1 |
| multi_hop | 14 | 2 |
| premissa_falsa | 11 | 3 |
| busca_direta | 39 | 4 |

Somando 11 + 14 + 11 + 13 = **49**. A evolução (8 ouro) precisa ser **regenerada** com acórdãos de mesma tese, e isso não está na lista abaixo.

Nas tabelas, **Suporte nos 30** diz quantos acórdãos do gabarito aparecem nos 30 chunks da busca (ex.: 1/2). **Nota** é a do juiz Opus.

## 1. `sem_respaldo` (11): conferir contra os 30 chunks

A abstenção fixa foi aceita sem olhar a busca, e a base tem acórdãos de pessoal. Para cada par: se os 30 chunks respondem, vira `busca_direta`; se não respondem, fica; se for ambíguo, sai.

| Id | Pergunta | Suporte nos 30 | Nota |
|---|---|:---:|:---:|
| sem_respaldo-001 | A filha maior de um ex-combatente, que não é inválida, pode ser considerada dependente para fins de obtenção… | — | 9 |
| sem_respaldo-002 | Quais documentos devem ser incluídos nos processos de pagamento de auxílio-funeral, independentemente de quem… | — | 9 |
| sem_respaldo-003 | Como a regra de transição do art. 8º, inciso II, da EC 20/1998 se aplica aos magistrados que não atendiam aos… | — | 8 |
| sem_respaldo-004 | As entidades do Sistema S devem publicar os resultados de todas as fases do processo seletivo de pessoal em s… | — | 9 |
| sem_respaldo-006 | Quais são os requisitos mínimos que uma certidão deve conter para comprovar o tempo de serviço de um servidor… | — | 8 |
| sem_respaldo-008 | Como a Lei nº 10.855/2004 tratou a regularização do pagamento de parcelas concedidas aos servidores do INSS,… | — | 9 |
| sem_respaldo-009 | É possível utilizar o tempo de aposentadoria para completar um período de serviço que não foi computado antes… | — | 8 |
| sem_respaldo-010 | É permitido um magistrado indicar um parente seu, até o terceiro grau, para o cargo de assessor em sua unidad… | — | 8 |
| sem_respaldo-011 | Como deve ser registrado no assentamento funcional de um servidor que teve um processo administrativo extinto… | — | 9 |
| sem_respaldo-012 | É permitido utilizar o tempo de serviço 'recibado' para fins de progressão funcional, mesmo que não haja comp… | — | 8 |
| sem_respaldo-013 | Um policial federal que não atendia aos requisitos para a aposentadoria especial conforme a Lei 3.313/1957 po… | — | 9 |

## 2. `multi_hop` (14)

Tipo com mais erro de resposta nos ouro (atribuição e inversão de tese). Conferir cada acórdão de suporte contra o enunciado de origem.

| Id | Pergunta | Suporte nos 30 | Nota |
|---|---|:---:|:---:|
| multi_hop-006 | Em caso de emergência que exige a contratação direta, qual a limitação quanto ao objeto da contratação e quai… | 1/2 | 8 |
| multi_hop-007 | É possível utilizar critérios técnicos objetivos com pontuação no credenciamento de peritos, mesmo que o cust… | 2/2 | 8 |
| multi_hop-010 | Como deve ser tratada a revisão do estudo técnico preliminar (ETP) durante a fase interna da licitação, e qua… | 1/2 | 8 |
| multi_hop-011 | Como é calculado o superfaturamento em casos de contratações de obras complexas ou serviços de elevada especi… | 1/2 | 8 |
| multi_hop-012 | Em que situação é permitida a abertura do sigilo do custo estimado da contratação em licitações regidas pela… | 2/2 | 8 |
| multi_hop-015 | Qual é a condição necessária para que o pagamento antecipado em contratos possa ser realizado de forma regula… | 1/2 | 8 |
| multi_hop-018 | É possível exigir o capital social integralizado mínimo como condição de habilitação econômico-financeira em… | 1/2 | 8 |
| multi_hop-022 | Como deve ser feita a análise de economicidade em contratos de obras públicas de infraestrutura ferroviária,… | 0/2 | 8 |
| multi_hop-024 | Como deve ser realizada a pesquisa de preços em uma licitação para aquisição de bens de alto valor da área da… | 2/2 | 8 |
| multi_hop-027 | Qual é a orientação do TCU sobre a análise das intenções de recurso no pregão, quanto ao exame do mérito do p… | 1/2 | 9 |
| multi_hop-030 | É possível exigir que os produtos sejam exclusivamente nacionais em uma licitação e utilizar o Comprasnet com… | 2/2 | 8 |
| multi_hop-031 | Qual é a condição necessária para que a variação cambial possa ser considerada como justificativa para o reeq… | 2/2 | 8 |
| multi_hop-034 | Como deve ser realizada a fiscalização de contratos de aquisição de bens de alto valor na área da saúde, com… | 2/2 | 8 |
| multi_hop-036 | É possível a admissão de documentos durante as fases de classificação ou habilitação, mesmo que eles sejam ap… | 1/2 | 8 |

## 3. `premissa_falsa` (11)

Conferir se a premissa é falsa mesmo, e se o acórdão de suporte a contradiz.

| Id | Pergunta | Suporte nos 30 | Nota |
|---|---|:---:|:---:|
| premissa_falsa-003 | Em qual acórdão o TCU autorizou a inabilitação de licitante com base apenas na declaração de inidoneidade, me… | 1/1 | 9 |
| premissa_falsa-005 | Em qual acórdão o TCU autorizou a restrição da emissão de atestados de capacidade técnica a determinados segm… | 1/1 | 8 |
| premissa_falsa-006 | Em qual acórdão o TCU autorizou a desclassificação de licitante apenas por apresentar uma taxa de BDI acima d… | 1/1 | 9 |
| premissa_falsa-007 | Em qual acórdão o TCU autorizou a utilização do critério de desempenho pretérito na execução de contratos com… | 1/1 | 8 |
| premissa_falsa-009 | Em qual acórdão o TCU autorizou a desclassificação de uma proposta com base em vícios sanáveis de amostra, me… | 1/1 | 9 |
| premissa_falsa-010 | Em qual acórdão o TCU autorizou a exigência de atestados de capacidade técnica sem a demonstração de relevânc… | 1/1 | 9 |
| premissa_falsa-011 | Em qual acórdão o TCU autorizou a exigência de que a atestação de capacidade técnico-operacional de uma empre… | 1/1 | 9 |
| premissa_falsa-012 | Em qual acórdão o TCU autorizou a exigência de capital social integralizado mínimo como condição de habilitaç… | 1/1 | 9 |
| premissa_falsa-013 | Em qual acórdão o TCU autorizou a utilização do sistema de registro de preços para a realização de uma contra… | 1/1 | 9 |
| premissa_falsa-014 | Em qual acórdão o TCU autorizou a retificação de um edital que altera substancialmente a documentação necessá… | 1/1 | 9 |
| premissa_falsa-015 | Em qual acórdão o TCU autorizou a exigência do Certificado de Boas Práticas de Fabricação e Controle (CBPF) c… | 1/1 | 9 |

## 4. `busca_direta` (39): fazer pelo menos 13

Menor risco. Na amostra, 3 de 10 foram editados (pergunta que troca o fato do enunciado). Sugestão: começar pelos que têm suporte fora dos 30 chunks, onde o par também testa a busca.

| Id | Pergunta | Suporte nos 30 | Nota |
|---|---|:---:|:---:|
| busca_direta-001 | É permitida a contratação direta de serviços de instituição financeira oficial capacitada por conselhos de fi… | 1/1 | 9 |
| busca_direta-002 | Durante uma licitação, a Administração prestou esclarecimentos sobre o objeto do contrato. É possível interpr… | 0/1 | 9 |
| busca_direta-004 | É possível que sociedades de economia mista utilizem o credenciamento como forma de contratação, mesmo que nã… | 1/1 | 8 |
| busca_direta-006 | É permitida a apresentação de propostas com taxa de administração negativa em licitações para prestação de se… | 1/1 | 9 |
| busca_direta-008 | Quais diretrizes devem ser observadas pelos órgãos da Administração Pública ao elaborar matrizes de riscos em… | 1/1 | 8 |
| busca_direta-011 | Em quais situações a vedação ao somatório de atestados de capacidade técnica é aplicável, segundo o TCU? | 1/1 | 9 |
| busca_direta-012 | Quais irregularidades podem ocorrer no regime de empreitada por preço global, segundo o TCU? | 0/1 | 8 |
| busca_direta-013 | É permitida a exigência simultânea da garantia de execução contratual e do seguro-garantia com cláusula de re… | 1/1 | 9 |
| busca_direta-014 | É permitida a alteração de uma cláusula do edital de licitação que possa influenciar as propostas dos partici… | 1/1 | 9 |
| busca_direta-015 | Em que situação o TCU considera adequada a exigência de número mínimo de atestados técnicos na licitação? | 1/1 | 8 |
| busca_direta-016 | Qual é a consequência legal da ausência de justificativas para a escolha do critério de medição em licitações… | 1/1 | 8 |
| busca_direta-017 | Em caso de uma licitante vencedora oferecer preços consideravelmente inferiores aos estimados pela empresa es… | 1/1 | 8 |
| busca_direta-019 | Qual é a orientação do TCU sobre a apresentação de intenção de recurso em pregões, quando essa intenção não d… | 1/1 | 9 |
| busca_direta-020 | Em uma licitação dividida por lotes, é permitido que a garantia da proposta seja exigida com base no valor to… | 1/1 | 8 |
| busca_direta-021 | Deve a investigação geológica ser realizada antes da licitação em obras e serviços de engenharia? | 1/1 | 9 |
| busca_direta-023 | Em uma licitação de registro de preços com cotação parcial, se uma proposta tem o menor preço, mas para um qu… | 1/1 | 8 |
| busca_direta-025 | Em uma licitação para contratação de seguro de responsabilidade civil por uma empresa estatal, é permitida a… | 1/1 | 9 |
| busca_direta-026 | Em uma licitação de obras e serviços de engenharia realizada por uma empresa estatal, é necessário disponibil… | 1/1 | 9 |
| busca_direta-027 | Em uma licitação que exige atestados de qualificação técnica, a Administração deve exigir, na subcontratação,… | 1/1 | 9 |
| busca_direta-029 | Em uma licitação por pregão, se o licitante vencedor oferece um valor inferior ao orçado, a Administração dev… | 1/1 | 8 |
| busca_direta-032 | Qual é o entendimento do TCU sobre a comprovação da exclusividade de marca como requisito para a inexigibilid… | 1/1 | 9 |
| busca_direta-033 | Qual é a consequência jurídica da falta de publicação de reabertura da sessão pública em um pregão eletrônico… | 1/1 | 8 |
| busca_direta-034 | É permitida a participação de uma entidade sem fins lucrativos em uma licitação, caso ela utilize benefícios… | 1/1 | 9 |
| busca_direta-035 | Uma empresa estatal pretende contratar um serviço que está incluído no seu objeto social. Pode essa empresa o… | 1/1 | 9 |
| busca_direta-036 | Em uma licitação para locação de veículos, qual análise deve ser realizada no estudo técnico preliminar, segu… | 1/1 | 8 |
| busca_direta-037 | Quais são os requisitos legais para a alteração de um projeto licitado durante a execução de um contrato? | 1/1 | 8 |
| busca_direta-038 | Qual a consequência jurídica da não instauração de processo administrativo contra um licitante que não entreg… | 1/1 | 9 |
| busca_direta-039 | Uma empresa estatal pretende contratar um serviço que está incluído no seu objeto social. Pode ela omitir a r… | 1/1 | 9 |
| busca_direta-040 | Como deve ser estruturada a valoração dos quesitos técnicos em uma licitação do tipo técnica e preço, segundo… | 1/1 | 8 |
| busca_direta-044 | De acordo com o TCU, é necessário que todos os requisitos de habilitação econômico-financeira sejam atendidos… | 1/1 | 8 |
| busca_direta-046 | Em uma licitação para locação de equipamentos, é considerada ilegal a ausência de estudos técnicos que identi… | 1/1 | 8 |
| busca_direta-047 | É possível contratar uma empresa cujo sócio cotista é servidor do órgão contratante, desde que não tenha capa… | 1/1 | 8 |
| busca_direta-048 | É permitido que o mesmo servidor que elabora o termo de referência também conduza a fase externa do pregão? | 0/1 | 9 |
| busca_direta-049 | Em uma licitação para contratação de serviços de gerenciamento de frota com manutenção de veículos por meio d… | 1/1 | 8 |
| busca_direta-050 | Como deve ser feita a avaliação de superfaturamento em contratos com aditivos que incluem novos serviços? | 1/1 | 8 |
| busca_direta-052 | É permitida a utilização de fase randômica de lances em licitações realizadas por empresa estatal sob a Lei 1… | 1/1 | 8 |
| busca_direta-053 | O pregoeiro deve apenas indicar os itens com inconsistências na planilha de preços ou também deve explicar qu… | 1/1 | 8 |
| busca_direta-054 | É permitido exigir título acadêmico de mestre ou doutor como condição de habilitação em licitação para contra… | 1/1 | 9 |
| busca_direta-055 | Em uma licitação para contratação de serviços continuados com dedicação exclusiva de mão de obra, qual o requ… | 1/1 | 8 |
