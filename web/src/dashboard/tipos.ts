export type OrigemMetrica = 'ragas' | 'projeto'

export interface ItemMetrica {
  nome: string
  papel: string
  estado: string
}

export interface FamiliaMetrica {
  id: OrigemMetrica
  titulo: string
  entra: string
  itens: ItemMetrica[]
}

/** Separação fixa. O texto do RAGAS abaixo é o fallback, quando o json não traz notas. */
export const FAMILIAS_METRICA: FamiliaMetrica[] = [
  {
    id: 'ragas',
    titulo: 'RAGAS',
    entra:
      'Entram a resposta gerada, o trecho recuperado e a referência. A fidelidade olha o trecho. A correção factual olha a referência. Nesta tela não há número: a biblioteca não foi executada.',
    itens: [
      {
        nome: 'Fidelidade',
        papel: 'Faithfulness. Cada frase da resposta está no trecho recuperado.',
        estado: 'não rodada',
      },
      {
        nome: 'Correção factual',
        papel: 'FactualCorrectness. A resposta confere com a referência do gabarito.',
        estado: 'não rodada',
      },
    ],
  },
  {
    id: 'projeto',
    titulo: 'Código do projeto',
    entra: 'Conta própria, sem a biblioteca RAGAS.',
    itens: [
      {
        nome: 'Recall e Hit',
        papel:
          'Dos acórdãos que a resposta deveria citar, quantos apareceram na lista. Hit vale 1 se pelo menos um apareceu. No piloto de 10, com a busca de produção e K = 30, Recall@30 = 0,85 e Hit@30 = 0,90. Exemplo, multi_hop-002: o gabarito tem o 519/2025 e o 2939/2021. O 519 entrou na posição 18 e o 2939 ficou de fora. Nesse par, Recall@30 = 0,50 e Hit@30 = 1.',
        estado: 'medida no piloto',
      },
      {
        nome: 'Citação',
        papel:
          'Ainda sem série nos geradores. O código lê cada “Acórdão NÚMERO/ANO-COLEGIADO” da resposta. Precisão = citações que batem com o gabarito, divididas pelas citações feitas. Revocação = acórdãos do gabarito que foram citados, divididos pelos acórdãos do gabarito. Citou um número que não estava nos 30 chunks: conta como fora do contexto. Exemplo do que contaria: escrever Acórdão 519/2025-Plenário quando o 519/2025-Plenário está no gabarito.',
        estado: 'código pronto, sem série',
      },
      {
        nome: 'Abstenção',
        papel:
          'A resposta usa a frase “Não encontrei, nos acórdãos recuperados, fundamento para responder a esta pergunta.” Abstenção correta: a pergunta é fora de escopo, como os 15 sem_respaldo. Abstenção indevida: o gabarito tem acórdão e o modelo mesmo assim se recusou. A taxa dos geradores ainda não foi medida.',
        estado: 'código pronto, sem série',
      },
      {
        nome: 'Latência',
        papel:
          'Segundos de uma chamada, medidos no cliente. No juiz Opus, 20 pares, a mediana foi 2,1 s por par. Esse número não inclui a busca. A série de latência do Qwen, do Sabiá e do GPT nos 10 pares ainda não rodou.',
        estado: 'medida no juiz',
      },
      {
        nome: 'Custo',
        papel:
          'Os 20 pares do juiz custaram cerca de US$ 0,07. A conta usada foi US$ 5 por milhão de tokens de entrada e US$ 25 por milhão de saída do Opus. O cliente do Qwen, do Sabiá e do GPT devolve custo zero: o código não tem a tabela de preço desses modelos.',
        estado: 'medida no juiz',
      },
    ],
  },
]

export interface Metricas {
  gerado_em: string
  fonte: string
  corpus: {
    acordaos: number
    periodo: string
    tokens_voto_acordao_est: number
    tokens_com_relatorio_est: number
    chunks_indexados: number
    qdrant_sqlite_mb: number
    indice: string
    embedding: string
    reranker: string
  }
  arquitetura: {
    chunking: string
    tamanho: number
    sobreposicao: number
    cabecalho: boolean
    variante: string
    k: number
    k_candidatos: number
    filtros_fixos_secoes: string[]
    timeout_consulta_s: number
    ollama_keep_alive: string
    hardware: string
    num_ctx: Record<string, number>
  }
  golden: {
    candidatos: number
    candidatos_por_tipo: Record<string, number>
    piloto_juiz: number
    revisao_humana: number
    publicados: number
    rejeitados: number
    publicados_por_tipo: Record<string, number>
    decisoes_revisao: Record<string, number>
    revisor: string
    funil: { etapa: string; n: number }[]
  }
  juiz_opus: {
    modelo: string
    n: number
    veredictos: Record<string, number>
    tokens_entrada: { soma: number; media: number; min: number; max: number }
    tokens_saida: { soma: number; media: number; min: number; max: number }
    latencia_s: { soma: number; media: number; p50: number; min: number; max: number }
    tok_s_saida_approx: number
    nota_media: number
    custo_usd_approx: number
  }
  smokes: {
    modelo: string
    provedor: string
    status: string
    data?: string
    segundos_approx?: number
    tokens_saida?: number
    tok_s?: number
    n_trechos?: number
    nota: string
  }[]
  experimentos: {
    status: string
    estagio1: string
    estagio2: string
    meta_golden: string
    revalidacao_juiz?: {
      n: number
      mudaram_n: number
      duvida: number
      funil: string
      mudaram: { id: string; anterior: string; novo: string }[]
    } | null
    ragas?: {
      gerador: string
      n: number
      avaliados: number
      abstencoes: number
      fidelidade: number | null
      correcao_factual: number | null
      juiz: string
      por_tipo?: {
        tipo: string
        n: number
        avaliados: number
        abstencoes: number
        fidelidade: number | null
        correcao_factual: number | null
      }[]
    }[] | null
    recuperacao?: {
      n: number
      indice: string
      baseline: Record<string, number>
      expansao: Record<string, number>
      rerank?: Record<string, number>
      reranker?: string
      pool_rerank?: number
      producao?: {
        variante: string
        k: number
        reranker: string
        metricas: Record<string, number>
        multi_hop: { id: string; gabarito: { chave: string; pos: string }[] }[]
      }
      multi_hop: {
        id: string
        gabarito: { chave: string; base: string; exp: string; rerank?: string }[]
      }[]
    } | null
  }
}
