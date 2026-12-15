import type { Filtros, Provedor, Resposta, Trecho } from './tipos'

export class ErroApi extends Error {}

/** Limite do spinner na UI — gerações longas / fila na GPU não podem travar para sempre. */
export const TIMEOUT_CONSULTA_MS = 180_000

const MSG_TIMEOUT =
  'A consulta demorou demais, tente de novo ou troque de modelo'

export type EventoStream =
  | { tipo: 'inicio'; provedor: string; modelo: string; pergunta: string }
  | {
      tipo: 'trechos'
      trechos: Trecho[]
      filtros: Filtros
      n_trechos: number
      segundos_busca: number
    }
  | { tipo: 'delta'; texto: string }
  | {
      tipo: 'progresso'
      segundos_busca: number
      segundos_geracao: number
      segundos_total: number
      tokens_entrada: number
      tokens_saida: number
      tokens_por_segundo: number
      n_trechos: number
      provedor: string
      modelo: string
    }
  | { tipo: 'final'; resposta: Resposta }
  | { tipo: 'erro'; mensagem: string }

async function lerSse(
  corpo: ReadableStream<Uint8Array>,
  onEvento: (evento: EventoStream) => void,
  signal: AbortSignal,
): Promise<void> {
  const leitor = corpo.getReader()
  const decoder = new TextDecoder()
  let buffer = ''
  try {
    while (true) {
      if (signal.aborted) throw new DOMException('Aborted', 'AbortError')
      const { done, value } = await leitor.read()
      if (done) break
      buffer += decoder.decode(value, { stream: true })
      const partes = buffer.split('\n\n')
      buffer = partes.pop() ?? ''
      for (const bloco of partes) {
        for (const linha of bloco.split('\n')) {
          const trim = linha.trim()
          if (!trim.startsWith('data:')) continue
          const json = trim.slice(5).trim()
          if (!json) continue
          onEvento(JSON.parse(json) as EventoStream)
        }
      }
    }
  } finally {
    leitor.releaseLock()
  }
}

/**
 * Consulta em SSE: emite pedaços via `onEvento` e devolve a Resposta final.
 * Mantém timeout de 180s e AbortController.
 */
export async function perguntar(
  pergunta: string,
  filtros: Filtros,
  provedor: Provedor,
  modelo: string,
  onEvento?: (evento: EventoStream) => void,
  timeoutMs: number = TIMEOUT_CONSULTA_MS,
): Promise<Resposta> {
  const ctrl = new AbortController()
  const timer = setTimeout(() => ctrl.abort(), timeoutMs)
  let respostaHttp: Response
  try {
    respostaHttp = await fetch('/api/perguntar', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'text/event-stream',
      },
      body: JSON.stringify({ pergunta, filtros, provedor, modelo }),
      signal: ctrl.signal,
    })
  } catch (e) {
    if (e instanceof DOMException && e.name === 'AbortError') {
      throw new ErroApi(MSG_TIMEOUT)
    }
    if (ctrl.signal.aborted) {
      throw new ErroApi(MSG_TIMEOUT)
    }
    throw new ErroApi(
      'Não consegui falar com a API. Ela sobe com `uvicorn tcu_pactum.assistente.api:app` na raiz do repositório.',
    )
  }

  if (respostaHttp.status === 503) {
    clearTimeout(timer)
    throw new ErroApi('O índice ainda está carregando. Tente de novo em alguns segundos.')
  }
  if (!respostaHttp.ok) {
    clearTimeout(timer)
    const corpo = await respostaHttp.text()
    throw new ErroApi(`A API respondeu ${respostaHttp.status}: ${corpo.slice(0, 300)}`)
  }
  if (!respostaHttp.body) {
    clearTimeout(timer)
    throw new ErroApi('A API não devolveu corpo em stream.')
  }

  let final: Resposta | null = null
  let erroStream: string | null = null
  try {
    await lerSse(
      respostaHttp.body,
      (evento) => {
        onEvento?.(evento)
        if (evento.tipo === 'final') final = evento.resposta
        if (evento.tipo === 'erro') erroStream = evento.mensagem
      },
      ctrl.signal,
    )
  } catch (e) {
    if (e instanceof DOMException && e.name === 'AbortError') {
      throw new ErroApi(MSG_TIMEOUT)
    }
    if (ctrl.signal.aborted) {
      throw new ErroApi(MSG_TIMEOUT)
    }
    throw e
  } finally {
    clearTimeout(timer)
  }

  if (erroStream) throw new ErroApi(erroStream)
  if (!final) throw new ErroApi('A API encerrou o stream sem resposta final.')
  return final
}
