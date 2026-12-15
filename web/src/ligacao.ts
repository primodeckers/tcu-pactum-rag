import type { Trecho } from './tipos'

interface Ref {
  numero: number
  ano: number
  colegiado: string | null
}

const CITACAO =
  /Ac[óo]rd[ãa]os?\s+(?:n[º°o.]\s*)?(\d[\d.]*)\/(\d{4})(?:\s*[-–—]\s*TCU)?(?:\s*[-–—]\s*(Plen[áa]rio|(?:1ª|2ª|Primeira|Segunda)\s+C[âa]mara))?/gi

function colegiado(texto: string | undefined): string | null {
  if (!texto) return null
  const t = texto.toLowerCase()
  if (t.startsWith('plen')) return 'Plenário'
  if (t.startsWith('1') || t.startsWith('primeira')) return 'Primeira Câmara'
  if (t.startsWith('2') || t.startsWith('segunda')) return 'Segunda Câmara'
  return null
}

const UMA_CITACAO = new RegExp(CITACAO.source, 'i')

export function lerRef(texto: string): Ref | null {
  const m = UMA_CITACAO.exec(texto)
  if (!m) return null
  return { numero: Number(m[1].replace(/\./g, '')), ano: Number(m[2]), colegiado: colegiado(m[3]) }
}

function mesmaDecisao(a: Ref, b: Ref): boolean {
  if (a.numero !== b.numero || a.ano !== b.ano) return false
  return a.colegiado === null || b.colegiado === null || a.colegiado === b.colegiado
}

export interface Pedaco {
  texto: string
  /** Índice do trecho (base 0) quando o pedaço é uma citação encontrada entre os trechos. */
  indice?: number
  /** Citação de acórdão que a busca não trouxe. */
  semFonte?: boolean
}

export interface Paragrafo {
  pedacos: Pedaco[]
  indices: number[]
}

function indiceDoTrecho(ref: Ref, refs: (Ref | null)[]): number {
  return refs.findIndex((r) => r !== null && mesmaDecisao(ref, r))
}

const SO_CITACOES = /^\s*(?:Ac[óo]rd[ãa]os?[^()]*?)\s*$/i

/**
 * Divide a resposta em blocos e liga cada citação ao trecho de mesmo acórdão.
 * Frase com citação vira bloco próprio (afirmação); frases seguidas sem citação ficam juntas.
 */
export function ligar(resposta: string, trechos: Trecho[]): Paragrafo[] {
  const refs = trechos.map((t) => lerRef(t.acordao))
  const blocos: Paragrafo[] = []
  for (const paragrafo of resposta.split(/\n+/).map((p) => p.trim()).filter(Boolean)) {
    let corrido: Paragrafo | null = null
    for (const frase of frases(paragrafo)) {
      const bloco = ligarFrase(frase, refs)
      if (bloco.indices.length) {
        blocos.push(bloco)
        corrido = null
      } else if (corrido) {
        corrido.pedacos.push({ texto: ' ' }, ...bloco.pedacos)
      } else {
        corrido = bloco
        blocos.push(bloco)
      }
    }
  }
  return blocos
}

function ligarFrase(p: string, refs: (Ref | null)[]): Paragrafo {
  const indices: number[] = []
  const anotar = (i: number) => {
    if (i >= 0 && !indices.includes(i)) indices.push(i)
  }
  // Parênteses só com citações que a busca trouxe viram marcador [n]: o fio mostra o acórdão.
  const limpo = p.replace(/\s*\(([^()]*)\)/g, (todo, dentro: string) => {
    if (!SO_CITACOES.test(dentro)) return todo
    const achados = [...dentro.matchAll(CITACAO)].map((m) => lerRef(m[0]))
    if (!achados.length || achados.some((r) => !r || indiceDoTrecho(r, refs) < 0)) return todo
    achados.forEach((r) => anotar(indiceDoTrecho(r!, refs)))
    return ''
  })
  const pedacos: Pedaco[] = []
  let ultimo = 0
  for (const m of limpo.matchAll(CITACAO)) {
    const inicio = m.index ?? 0
    if (inicio > ultimo) pedacos.push({ texto: limpo.slice(ultimo, inicio) })
    const ref = lerRef(m[0])
    const i = ref ? indiceDoTrecho(ref, refs) : -1
    anotar(i)
    pedacos.push(i >= 0 ? { texto: m[0], indice: i } : { texto: m[0], semFonte: true })
    ultimo = inicio + m[0].length
  }
  if (ultimo < limpo.length) pedacos.push({ texto: limpo.slice(ultimo) })
  return { pedacos, indices }
}

const VAZIAS = new Set(
  'para pela pelo pelos pelas como mais quando onde qual quais sobre entre esta este essa esse isso deve devem pode podem será sendo foram seus suas tribunal acordao acórdão'.split(
    ' ',
  ),
)

function palavras(texto: string): Set<string> {
  return new Set(
    texto
      .toLowerCase()
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .split(/[^a-z0-9]+/)
      .filter((p) => p.length > 3 && !VAZIAS.has(p)),
  )
}

export function frases(texto: string): string[] {
  return texto
    .split(/(?<=[.;!?])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9"“])/)
    .map((f) => f.trim())
    .filter(Boolean)
}

/** Frase do trecho com mais palavras em comum com a referência (pergunta ou afirmação). */
export function melhorFrase(lista: string[], referencia: string): number {
  const alvo = palavras(referencia)
  let melhor = 0
  let pontos = -1
  lista.forEach((f, i) => {
    let n = 0
    for (const p of palavras(f)) if (alvo.has(p)) n++
    if (n > pontos) {
      pontos = n
      melhor = i
    }
  })
  return melhor
}

export function textoDoParagrafo(p: Paragrafo): string {
  return p.pedacos.map((x) => x.texto).join('')
}
