import type { ReactNode } from 'react'

/**
 * Junta negrito/itálico que o modelo partiu em várias linhas, para o `ligar`
 * (que corta em `\n`) não deixar `**` órfão na tela.
 */
export function achatarMarkdown(texto: string): string {
  const junta = (_: string, delim: string, inner: string) =>
    `${delim}${inner.replace(/\s*\n+\s*/g, ' ').trim()}${delim}`
  return texto
    .replace(/(\*\*\*|___)([\s\S]+?)\1/g, junta)
    .replace(/(\*\*|__)([\s\S]+?)\1/g, junta)
}

/** Remove `*` / `**` que sobraram sem par (ex.: após corte em pedaços). */
export function limparMarcadoresSoltos(texto: string): string {
  return texto.replace(/\*{1,3}/g, '')
}

/** Inline: ***bi***, **negrito**, *itálico*, `código`. Sem HTML cru. */
const INLINE =
  /(\*\*\*|___)([\s\S]+?)\1|(\*\*|__)([\s\S]+?)\3|(\*|_)([^*_\n]+?)\5|`([^`\n]+)`/g

function nos(texto: string, chave: string): ReactNode[] {
  const out: ReactNode[] = []
  let ultimo = 0
  let n = 0
  for (const m of texto.matchAll(INLINE)) {
    const inicio = m.index ?? 0
    if (inicio > ultimo) out.push(limparMarcadoresSoltos(texto.slice(ultimo, inicio)))
    const k = `${chave}-${n++}`
    if (m[1]) out.push(<strong key={k}><em>{limparMarcadoresSoltos(m[2])}</em></strong>)
    else if (m[3]) out.push(<strong key={k}>{limparMarcadoresSoltos(m[4])}</strong>)
    else if (m[5]) out.push(<em key={k}>{limparMarcadoresSoltos(m[6])}</em>)
    else out.push(<code key={k}>{m[7]}</code>)
    ultimo = inicio + m[0].length
  }
  if (ultimo < texto.length) out.push(limparMarcadoresSoltos(texto.slice(ultimo)))
  return out.length ? out : [limparMarcadoresSoltos(texto)]
}

/** Tira marcadores de lista/título no começo da linha; processa negrito/itálico. */
export function formatarMarkdown(texto: string, chave = 'md'): ReactNode {
  const limpo = texto
    .replace(/^#{1,6}\s+/, '')
    .replace(/^>\s+/, '')
    .replace(/^[*+-]\s+/, '')
  const partes = nos(limpo, chave)
  return partes.length === 1 && typeof partes[0] === 'string' ? partes[0] : <>{partes}</>
}
