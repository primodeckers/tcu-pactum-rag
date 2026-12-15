import type { Resposta } from './tipos'

/** Conteúdo do comp aprovado, aberto com ?exemplo. Dados ilustrativos, não são acórdãos reais. */
export const EXEMPLO: Resposta = {
  pergunta: 'É lícito exigir atestados de capacidade técnica acima de 50% do quantitativo licitado?',
  resposta: [
    'Não, salvo se devidamente justificado pelo agente público responsável, nos termos da legislação vigente e dos precedentes do Tribunal.',
    'A licitação exige a comprovação de capacidade técnica compatível com o objeto, responsável pela execução. (Acórdão 1621/2021-Plenário)',
    'A licitação exige a comprovação de capacidade técnica compatível com o objeto. (Acórdão 1378/2023-Plenário)',
    'A licitação exige a comprovação pelo agente, nos termos dos precedentes do Tribunal e da motivação técnica. (Acórdão 534/2026-Plenário)',
  ].join('\n\n'),
  abstencao: false,
  citacoes: [
    { acordao: 'Acórdão 1621/2021-Plenário', no_contexto: true },
    { acordao: 'Acórdão 1378/2023-Plenário', no_contexto: true },
    { acordao: 'Acórdão 534/2026-Plenário', no_contexto: true },
  ],
  trechos: [
    {
      acordao: 'Acórdão 1621/2021-Plenário',
      secao: 'Voto',
      data_sessao: '2021-05-12',
      relator: 'Ministro Aroldo Cedraz',
      regime: '8.666',
      texto: 'A licitação exige a comprovação de capacidade técnica compatível com o objeto.',
      score: 0.91,
    },
    {
      acordao: 'Acórdão 1378/2023-Plenário',
      secao: 'Voto',
      data_sessao: '2023-11-22',
      relator: 'Ministro Vital do Rêgo',
      regime: '14.133',
      texto: 'A exigência de atestados deve ser justificada pelo agente público.',
      score: 0.88,
    },
    {
      acordao: 'Acórdão 534/2026-Plenário',
      secao: 'Acórdão',
      data_sessao: '2026-03-05',
      relator: 'Ministro Walton Alencar',
      regime: '14.133',
      texto: 'A limitação percentual deve ser analisada caso a caso pelo tribunal.',
      score: 0.85,
    },
  ],
  filtros: {},
  provedor: 'ollama',
  modelo: 'qwen3:14b',
  tokens_entrada: 3128,
  tokens_saida: 284,
  tokens_por_segundo: 22.9,
  n_trechos: 3,
  segundos_busca: 1.8,
  segundos_geracao: 12.4,
  segundos_total: 14.2,
}
