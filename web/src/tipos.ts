export type Colegiado = 'Plenário' | 'Primeira Câmara' | 'Segunda Câmara'
export type Regime = '8.666' | '14.133' | 'ambos' | 'nenhum'
export type Secao = 'Sumário' | 'Relatório' | 'Voto' | 'Acórdão' | 'Declaração de voto'

export interface Filtros {
  data_inicio?: string | null
  data_fim?: string | null
  colegiados?: Colegiado[] | null
  secoes?: Secao[] | null
  regimes?: Regime[] | null
}

export interface Trecho {
  acordao: string
  secao: Secao
  data_sessao: string
  relator: string
  regime: Regime
  texto: string
  score: number
}

export interface Citacao {
  acordao: string
  no_contexto: boolean
}

export type Provedor = 'ollama' | 'openai' | 'maritaca' | 'anthropic'

export interface Resposta {
  pergunta: string
  resposta: string
  abstencao: boolean
  citacoes: Citacao[]
  trechos: Trecho[]
  filtros: Filtros
  provedor: string
  modelo: string
  tokens_entrada: number
  tokens_saida: number
  tokens_por_segundo: number
  n_trechos: number
  segundos_busca: number
  segundos_geracao: number
  segundos_total: number
}

export type Lei = 'todas' | '8.666' | '14.133'
