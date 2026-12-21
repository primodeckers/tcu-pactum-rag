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
          'Nos 10 pares, com a busca de produção e K = 30. Sabiá: precisão 0,57 e revocação 0,65. GPT: 0,60 e 0,50. Qwen: 0,06 e 0,20. Precisão = citações que batem com o gabarito, divididas pelas citações feitas. Revocação = acórdãos do gabarito que foram citados. No multi_hop-004 os três ficam em zero: 469/2026 e 470/2022 não estavam nos 30 chunks.',
        estado: 'medida nos 10',
      },
      {
        nome: 'Abstenção',
        papel:
          'A resposta usa a frase “Não encontrei, nos acórdãos recuperados, fundamento para responder a esta pergunta.” Nas duas premissas falsas dos 10, Sabiá e GPT usaram essa frase. O Qwen respondeu as duas. Abstenção correta: Sabiá e GPT 1,00; Qwen 0,00. Abstenção indevida: 0 nos três.',
        estado: 'medida nos 10',
      },
      {
        nome: 'Latência',
        papel:
          'Segundos de uma chamada, medidos no cliente, sem a busca. Nos 10 pares: Sabiá 4,1 s, GPT 7,2 s, Qwen 16,3 s. No juiz Opus dos 20 pares do Golden, a mediana foi 2,1 s.',
        estado: 'medida nos 10',
      },
      {
        nome: 'Custo',
        papel:
          'O juiz Opus nas 40 respostas dos geradores custou US$ 0,72, a US$ 5 por milhão de tokens de entrada e US$ 25 por milhão de saída. Os 20 pares do Golden tinham custado cerca de US$ 0,07. O cliente do Qwen, do Sabiá e do GPT devolve custo zero: o código não tem a tabela de preço desses modelos.',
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
    num_ctx_experimento?: Record<string, number>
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
    v0?: {
      total: number
      ouro: number
      prata: number
      por_nivel_tipo: Record<string, Record<string, number>>
      revisados_humano: number
      rejeitados: number
      decisoes: Record<string, number>
      amostra_prata: { n: number; manter: number; editar: number; rejeitar: number }
      revisores: string
    } | null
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
    nota_juiz?: number
    latencia_s?: number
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
    geradores?: {
      n_pares: number
      k: number
      juiz: string
      regua: string
      custo_juiz_usd: number
      modelos: {
        modelo: string
        provedor: string
        n: number
        precisao_citacao: number | null
        revocacao_citacao: number | null
        latencia_s: number | null
        tokens_entrada: number
        tokens_saida: number
        abstencao: { abstencao_correta: number | null; abstencao_indevida: number | null }
        nota_juiz: number | null
        nota_min: number | null
        nota_max: number | null
        custo_juiz_usd: number | null
        exemplo_pior: { id: string; nota: number; motivo: string } | null
        nota_por_tipo?: Record<string, number | null>
      }[]
    } | null
    geradores_ouro?: Metricas['experimentos']['geradores']
    comparacoes_ouro?: {
      a: string
      b: string
      n: number
      diferenca: number
      ic95: [number, number]
    }[] | null
    juiz_piloto_comparado?: {
      modelo: string
      opus_antigo: number | null
      novo: number | null
    }[] | null
    ragas_geradores?: {
      pares: number
      juiz: string
      modelos: {
        gerador: string
        n: number
        avaliados: number
        abstencoes: number
        fidelidade: number | null
        correcao_factual: number | null
        contexto: string
        comparavel: boolean
        nota: string
      }[]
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
    recuperacao_golden?: Partial<Record<'ouro' | 'prata', RecallGolden>> | null
  }
}

export type RecallGolden = {
  data: string
  pares: number
  n: number
  sem_gabarito: number
  k_chunks: number
  metricas: Record<'producao' | 'sem_rerank' | 'rerank_50', Record<string, number>>
  por_tipo: Record<string, Record<string, number>>
  fora_dos_30: number
  evolucao_n: number
  evolucao_incompletos: number
}
