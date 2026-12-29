# Triagem preliminar dos 14 `multi_hop` da prata

Feita em 28/12/2026 por Claude Code, para o revisor conferir. **Não é decisão.** O roteiro com o texto de cada par está em `docs/CONFERENCIA_MULTI_HOP.md`.

**Como foi feita:** comparei a resposta de referência de cada par com o **texto do enunciado de origem** dos dois acórdãos de suporte. Li o enunciado inteiro; do voto li só o trecho que o roteiro traz (cerca de 900 caracteres), então um erro que dependa do voto completo pode ter passado. Foi a mesma checagem que a revisão humana do piloto fez, e o defeito que mais apareceu lá foi o mesmo: tese atribuída ao acórdão errado.

**Resumo:** manter 11, editar 3, rejeitar nenhum.

| Par | Sugestão | Por quê |
|---|---|---|
| multi_hop-006 | **editar** | A resposta diz que a empresa contratada "deve ter objeto social compatível" (1760/2021). O enunciado do 1760 vale só para as **dispensas do art. 4º da Lei 13.979/2020** (Covid) e cita a Lei 8.666. O 1340/2024 é da Lei 14.133 (art. 75, VIII). A resposta junta os dois como regra geral da emergência. Dizer que o 1760 é de dispensas da Lei 13.979/2020 resolve. |
| multi_hop-007 | manter (confiança média) | Cada metade bate com o enunciado. O "Sim" final junta duas teses independentes: o 533/2022 trata de pontuação no credenciamento de sociedades de advogados do Banco do Brasil, e o 2192/2025 trata do credenciamento de peritos custeado por particulares. Nenhum acórdão trata de pontuação **nos dois ao mesmo tempo**. |
| multi_hop-010 | manter | Resposta quase igual aos dois enunciados. |
| multi_hop-011 | **editar** (erro mais claro da lista) | A pergunta é sobre o método de superfaturamento por econometria em cartel (1866/2024). A resposta diz que "essa metodologia não se aplica a compras" e cita o 378/2023. Mas o 378/2023 trata de **compensação de itens** acima e abaixo da referência, que vale para obras e serviços e não para compras. É outra metodologia. O limite real do método do 1866 está no próprio enunciado: obra complexa ou serviço de elevada especificidade, e só quando os métodos tradicionais não permitem quantificar o dano. Reescrever o limite com isso e tirar o 378 (ou virar outra pergunta). |
| multi_hop-012 | manter | Resposta fiel aos dois enunciados. |
| multi_hop-015 | manter | Fiel. Fraco como multi-hop: os dois acórdãos dizem a mesma coisa (pagamento antecipado exige justificativa e garantias), com bases legais diferentes. |
| multi_hop-018 | manter | Fiel. As duas perguntas são independentes (capital social e recuperação judicial), mas a resposta as separa direito. |
| multi_hop-022 | manter (confiança média) | O 619/2024 está fiel. O 1735/2026 trata de superfaturamento em obra ferroviária, e a pergunta fala de "análise de economicidade sem correspondência no Sicro ou Sinapi". A ponte é razoável, mas não é a mesma situação. Os dois acórdãos estão fora dos 30 trechos: o par vai pesar no Recall. |
| multi_hop-024 | manter | Fiel aos dois enunciados. |
| multi_hop-027 | manter, **tipo discutível** | Os dois enunciados são idênticos. A resposta é fiel, mas é a mesma tese em dois acórdãos, não dois saltos. Pode ficar `multi_hop` com a observação, ou virar `busca_direta` com os dois acórdãos. |
| multi_hop-030 | manter (ressalva) | Fiel, mas as duas perguntas não têm relação (produto nacional e Comprasnet no maior lance). Par artificial; testa só se o modelo acha dois acórdãos soltos. |
| multi_hop-031 | manter | Fiel ao 1148/2022. O 8032/2023 pede mais (consequência que fuja da normalidade e onerosidade excessiva), e a resposta não menciona; isso a deixa incompleta, não errada. |
| multi_hop-034 | **editar** | A pergunta põe "entidades do Sistema S" e o par junta o 318/2026 com o 2717/2022. Só o 2717 é do Sistema S. O 318/2026 é uma consulta do **Ministério da Saúde** sobre pagamento parcelado, e a resposta atribui à fiscalização do Sistema S a segregação de funções que o 318 diz para a administração em geral. Ou tirar "Sistema S" da pergunta e da primeira metade, ou separar em dois pares. |
| multi_hop-036 | manter, **tipo discutível** | Igual ao 027: os dois enunciados são idênticos. O 4523/2026 está fora dos 30, então o par só mede se a busca acha o segundo acórdão da mesma tese. |

**Padrão que apareceu:** dos 14, 3 têm erro de atribuição (006, 011, 034), todos por **juntar o contexto de um acórdão com o de outro**, como a taxonomia de erros dos modelos mostrou. Esse é o erro que o juiz Opus não pegou: ele deu nota 8 ao 006, por exemplo. Isso reforça a leitura de que a prata, sem revisão, tem cerca de um erro a cada quatro pares.

**Limite:** a checagem foi contra o enunciado e um trecho do voto. Não li os acórdãos inteiros. Se a decisão de manter ou editar depender de algo que só está no inteiro teor, o revisor precisa abrir o acórdão.
