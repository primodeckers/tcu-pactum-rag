import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react'
import type { CSSProperties, FormEvent, KeyboardEvent } from 'react'
import { Link } from 'react-router-dom'
import './App.css'
import { ErroApi, perguntar, type EventoStream } from './api'
import { EXEMPLO } from './exemplo'
import { frases, ligar, melhorFrase, textoDoParagrafo } from './ligacao'
import { achatarMarkdown, formatarMarkdown } from './markdown'
import type { Paragrafo } from './ligacao'
import type { Colegiado, Filtros, Lei, Provedor, Resposta, Trecho } from './tipos'

const CORES = [
  '#7f1410', '#0c1d5c', '#1f4521', '#8a3d08', '#46297a',
  '#0b5258', '#5e3714', '#6e1546', '#3a4710', '#1b3f60',
]
const cor = (i: number) => CORES[i % CORES.length]

const ANOS = [2021, 2022, 2023, 2024, 2025, 2026]
const COLEGIADOS: Colegiado[] = ['Plenário', 'Primeira Câmara', 'Segunda Câmara']
const LEIS: { valor: Lei; rotulo: string }[] = [
  { valor: '8.666', rotulo: 'LEI 8.666' },
  { valor: '14.133', rotulo: 'LEI 14.133' },
  { valor: 'todas', rotulo: 'TODAS' },
]
const SUGESTOES = [
  'É lícito exigir atestados de capacidade técnica acima de 50% do quantitativo licitado?',
  'Quando a dispensa de licitação por emergência é considerada indevida pelo TCU?',
  'A Lei 14.133 mudou o entendimento sobre o reequilíbrio econômico-financeiro dos contratos?',
]

// Opus fica só como juiz (YAML/avaliação), não como gerador da consulta.
const MODELOS: { provedor: Provedor; modelo: string; rotulo: string }[] = [
  { provedor: 'ollama', modelo: 'qwen3:14b', rotulo: 'Qwen' },
  { provedor: 'ollama', modelo: 'gemma2:9b', rotulo: 'Gemma 2' },
  { provedor: 'maritaca', modelo: 'sabia-4', rotulo: 'Sabiá 4' },
  { provedor: 'openai', modelo: 'gpt-5.2', rotulo: 'GPT 5.2' },
]

type Estado =
  | { tipo: 'vazio' }
  | { tipo: 'pronto'; resposta: Resposta }
  | { tipo: 'erro'; mensagem: string }

const decimal = (n: number) =>
  n.toLocaleString('pt-BR', { minimumFractionDigits: 1, maximumFractionDigits: 1 })

function dataBR(iso: string): string {
  const [ano, mes, dia] = iso.split('-')
  return `${dia}/${mes}/${ano}`
}

const MINUSCULAS = new Set(['de', 'da', 'do', 'das', 'dos', 'e'])

function nomeProprio(nome: string): string {
  if (nome !== nome.toUpperCase()) return nome
  return nome
    .toLowerCase()
    .split(' ')
    .map((p, i) => (i > 0 && MINUSCULAS.has(p) ? p : p.charAt(0).toUpperCase() + p.slice(1)))
    .join(' ')
}

function tituloDoAcordao(acordao: string): string {
  return acordao.replace(/-\?$/, '').replace(/-(?=[^-/]*$)/, ' – ').toUpperCase()
}

function montarFiltros(inicio: string, fim: string, colegiados: Colegiado[], lei: Lei): Filtros {
  return {
    data_inicio: inicio ? `${inicio}-01-01` : null,
    data_fim: fim ? `${fim}-12-31` : null,
    colegiados: colegiados.length ? colegiados : null,
    regimes: lei === 'todas' ? null : [lei, 'ambos'],
  }
}

interface Fio {
  indice: number
  d: string
  fim: { x: number; y: number }
}

export default function App() {
  const exemplo = useMemo(() => new URLSearchParams(location.search).has('exemplo'), [])
  const [pergunta, setPergunta] = useState(exemplo ? EXEMPLO.pergunta : '')
  const [estado, setEstado] = useState<Estado>(
    exemplo ? { tipo: 'pronto', resposta: EXEMPLO } : { tipo: 'vazio' },
  )
  const [inicio, setInicio] = useState('')
  const [fim, setFim] = useState('')
  const [colegiados, setColegiados] = useState<Colegiado[]>([])
  const [lei, setLei] = useState<Lei>('todas')
  const [escolhaModelo, setEscolhaModelo] = useState(MODELOS[0])
  const [ativo, setAtivo] = useState<number | null>(null)
  const [abertos, setAbertos] = useState<Set<number>>(new Set())
  const [fios, setFios] = useState<Fio[]>([])
  const [transborda, setTransborda] = useState(false)
  const [saude, setSaude] = useState<{ pronto: boolean; modelo: string | null } | 'fora' | null>(null)

  const quadro = useRef<HTMLDivElement>(null)
  const textoAcetato = useRef<HTMLDivElement>(null)
  const painel = useRef<HTMLElement>(null)
  const paragrafosEl = useRef(new Map<number, HTMLElement>())
  const pontosEl = useRef(new Map<number, HTMLElement>())
  const consultaEmVoo = useRef(false)
  const [carregando, setCarregando] = useState(false)

  const resposta = estado.tipo === 'pronto' ? estado.resposta : null
  // Só lista accordion com trechos desta consulta; abstenção / retrieval vazio zera o painel.
  const temTrechos = Boolean(resposta && !resposta.abstencao && resposta.trechos.length > 0)
  const paragrafos: Paragrafo[] = useMemo(
    () =>
      resposta
        ? ligar(achatarMarkdown(resposta.resposta), temTrechos ? resposta.trechos : [])
        : [],
    [resposta, temTrechos],
  )
  const semFonte = resposta?.citacoes.filter((c) => !c.no_contexto) ?? []

  useEffect(() => {
    fetch('/api/saude')
      .then((r) => (r.ok ? r.json() : Promise.reject(r.status)))
      .then(setSaude)
      .catch(() => setSaude('fora'))
  }, [])

  const consultar = useCallback(
    async (texto: string, leiEscolhida: Lei) => {
      const limpo = texto.trim()
      if (limpo.length < 3 || consultaEmVoo.current) return
      consultaEmVoo.current = true
      setCarregando(true)
      setAtivo(null)
      setAbertos(new Set())
      // Zera trechos/fios antigos na hora — evita accordion residual enquanto a API responde.
      setEstado((atual) =>
        atual.tipo === 'pronto'
          ? {
              tipo: 'pronto',
              resposta: {
                ...atual.resposta,
                pergunta: limpo,
                resposta: '',
                abstencao: false,
                citacoes: [],
                trechos: [],
                n_trechos: 0,
              },
            }
          : atual,
      )
      try {
        const rascunho = (): Resposta => ({
          pergunta: limpo,
          resposta: '',
          abstencao: false,
          citacoes: [],
          trechos: [],
          filtros: montarFiltros(inicio, fim, colegiados, leiEscolhida),
          provedor: escolhaModelo.provedor,
          modelo: escolhaModelo.modelo,
          tokens_entrada: 0,
          tokens_saida: 0,
          tokens_por_segundo: 0,
          n_trechos: 0,
          segundos_busca: 0,
          segundos_geracao: 0,
          segundos_total: 0,
        })

        // Segura trechos até o 1º delta — um único paint com acordeão + texto.
        let trechosPendentes: Extract<EventoStream, { tipo: 'trechos' }> | null = null

        const aoEvento = (evento: EventoStream) => {
          if (evento.tipo === 'inicio') {
            trechosPendentes = null
            setEstado({
              tipo: 'pronto',
              resposta: {
                ...rascunho(),
                provedor: evento.provedor,
                modelo: evento.modelo,
              },
            })
            return
          }
          if (evento.tipo === 'trechos') {
            trechosPendentes = evento
            // Abstenção sem geração: final já traz tudo; se não houver delta, libera no final.
            return
          }
          if (evento.tipo === 'delta') {
            const pendente = trechosPendentes
            trechosPendentes = null
            setEstado((atual) => {
              const base = atual.tipo === 'pronto' ? atual.resposta : rascunho()
              return {
                tipo: 'pronto',
                resposta: {
                  ...base,
                  ...(pendente
                    ? {
                        trechos: pendente.trechos,
                        filtros: pendente.filtros,
                        n_trechos: pendente.n_trechos,
                        segundos_busca: pendente.segundos_busca,
                        segundos_total: pendente.segundos_busca + base.segundos_geracao,
                      }
                    : {}),
                  resposta: base.resposta + evento.texto,
                },
              }
            })
            return
          }
          if (evento.tipo === 'progresso') {
            setEstado((atual) => {
              const base = atual.tipo === 'pronto' ? atual.resposta : rascunho()
              return {
                tipo: 'pronto',
                resposta: {
                  ...base,
                  provedor: evento.provedor,
                  modelo: evento.modelo,
                  segundos_busca: evento.segundos_busca,
                  segundos_geracao: evento.segundos_geracao,
                  segundos_total: evento.segundos_total,
                  tokens_entrada: evento.tokens_entrada,
                  tokens_saida: evento.tokens_saida,
                  tokens_por_segundo: evento.tokens_por_segundo,
                  n_trechos: evento.n_trechos,
                },
              }
            })
          }
        }

        const r = await perguntar(
          limpo,
          montarFiltros(inicio, fim, colegiados, leiEscolhida),
          escolhaModelo.provedor,
          escolhaModelo.modelo,
          aoEvento,
        )
        setEstado({ tipo: 'pronto', resposta: r })
      } catch (e) {
        // Timeout (AbortError), rede ou HTTP — sempre sai do spinner no finally.
        const mensagem = e instanceof ErroApi ? e.message : String(e)
        setEstado({ tipo: 'erro', mensagem })
      } finally {
        consultaEmVoo.current = false
        setCarregando(false)
      }
    },
    [inicio, fim, colegiados, escolhaModelo],
  )

  const enviar = (e: FormEvent) => {
    e.preventDefault()
    void consultar(pergunta, lei)
  }

  const teclaNaPergunta = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      e.currentTarget.form?.requestSubmit()
    }
  }

  const escolherLei = (valor: Lei) => {
    setLei(valor)
    if (estado.tipo === 'pronto' && !exemplo) void consultar(pergunta, valor)
  }

  const recalcularFios = useCallback(() => {
    const p = painel.current
    if (p) setTransborda(p.scrollHeight - p.scrollTop - p.clientHeight > 2)
    const q = quadro.current
    const caixaTexto = textoAcetato.current?.getBoundingClientRect()
    const caixaPainel = painel.current?.getBoundingClientRect()
    if (!q || !caixaTexto || !caixaPainel || getComputedStyle(q).getPropertyValue('--fios').trim() === 'nao') {
      setFios([])
      return
    }
    const origem = q.getBoundingClientRect()
    const novos: Fio[] = []
    const ordem = [...new Set(paragrafos.flatMap((p) => p.indices))]
    paragrafos.forEach((p, n) => {
      const el = paragrafosEl.current.get(n)
      if (!el) return
      const a = el.getBoundingClientRect()
      const linha = parseFloat(getComputedStyle(el).lineHeight) || 20
      const sy = a.top + linha / 2
      if (sy < caixaTexto.top || sy > caixaTexto.bottom) return
      for (const i of p.indices) {
        const ponto = pontosEl.current.get(i)?.getBoundingClientRect()
        if (!ponto) continue
        const ey = ponto.top + ponto.height / 2
        if (ey < caixaPainel.top || ey > caixaPainel.bottom) continue
        const sx = Math.min(a.right, caixaTexto.right) + 6 - origem.left
        const ex = ponto.left + ponto.width / 2 - origem.left
        const lane = caixaPainel.left - origem.left + 10 + ordem.indexOf(i) * 7
        const y1 = sy - origem.top
        const y2 = ey - origem.top
        novos.push({ indice: i, d: `M${sx} ${y1}H${lane}V${y2}H${ex}`, fim: { x: ex, y: y2 } })
      }
    })
    setFios(novos)
  }, [paragrafos])

  useLayoutEffect(() => {
    recalcularFios()
    let vivo = true
    void document.fonts.ready.then(() => vivo && recalcularFios())
    const observador = new ResizeObserver(recalcularFios)
    if (quadro.current) observador.observe(quadro.current)
    if (painel.current) observador.observe(painel.current)
    if (textoAcetato.current) observador.observe(textoAcetato.current)
    return () => {
      vivo = false
      observador.disconnect()
    }
  }, [recalcularFios, abertos])

  const alternar = (i: number) =>
    setAbertos((atual) => {
      const novo = new Set(atual)
      if (novo.has(i)) novo.delete(i)
      else novo.add(i)
      return novo
    })

  const ativar = (i: number | null) => {
    setAtivo(i)
  }

  /** Clique no destaque: só reposiciona o acordeão no cabeçalho do item — não abre o cartão. */
  const irParaTrecho = (i: number) => {
    setAtivo(i)
    requestAnimationFrame(() => {
      const ponto = pontosEl.current.get(i)
      const cabecalho =
        ponto?.closest('h3') ??
        ponto?.closest('li')?.querySelector('.trecho-titulo') ??
        ponto?.closest('li')
      cabecalho?.scrollIntoView({ block: 'start', behavior: 'smooth' })
      window.setTimeout(recalcularFios, 320)
    })
  }

  const referenciaDe = (i: number) => {
    const p = paragrafos.find((x) => x.indices.includes(i))
    return p ? textoDoParagrafo(p) : (resposta?.pergunta ?? pergunta)
  }

  const filtroAtivo = (rotulo: string, valor: string) => (valor ? `${rotulo}: ${valor}` : rotulo)
  const periodo = inicio || fim ? `${inicio || '2021'}–${fim || '2026'}` : ''

  return (
    <div className="mesa">
      <div className="quadro" ref={quadro}>
        <div className="folha" aria-hidden="true">
          <span className="furo" />
          <span className="furo" />
          <span className="furo" />
          <span className="lombada">TCU-PACTUM · CONSULTA DE JURISPRUDÊNCIA · ACÓRDÃOS 2021–2026</span>
        </div>

        <header className="cabecalho">
          <h1 className="marca">TCU-PACTUM</h1>
          <Link className="link-dashboard" to="/dashboard">Métricas</Link>
          <nav className="filtros" aria-label="Filtros da consulta">
            <button type="button" className="filtro filtro-periodo" popoverTarget="pop-periodo">
              {filtroAtivo('PERÍODO', periodo)}
            </button>
            <span className="filtro-barra" aria-hidden="true">|</span>
            <button type="button" className="filtro filtro-colegiado" popoverTarget="pop-colegiado">
              {filtroAtivo('COLEGIADO', colegiados.length ? String(colegiados.length) : '')}
            </button>
            <button type="button" className="filtro filtro-lei" popoverTarget="pop-lei">
              {filtroAtivo('LEI', lei === 'todas' ? '' : lei)}
            </button>
            <span className="filtro-barra" aria-hidden="true">|</span>
            <button type="button" className="filtro filtro-modelo" popoverTarget="pop-modelo">
              {filtroAtivo('MODELO', escolhaModelo.rotulo)}
            </button>
          </nav>
          <p className="aviso">NÃO É SERVIÇO OFICIAL DO TCU</p>
        </header>

        <div id="pop-periodo" popover="auto" className="divisoria divisoria-periodo">
          <p className="divisoria-titulo">PERÍODO DA SESSÃO</p>
          <label>
            De
            <select value={inicio} onChange={(e) => setInicio(e.target.value)}>
              <option value="">2021</option>
              {ANOS.map((a) => (
                <option key={a} value={a}>{a}</option>
              ))}
            </select>
          </label>
          <label>
            Até
            <select value={fim} onChange={(e) => setFim(e.target.value)}>
              <option value="">2026</option>
              {ANOS.map((a) => (
                <option key={a} value={a}>{a}</option>
              ))}
            </select>
          </label>
        </div>
        <div id="pop-colegiado" popover="auto" className="divisoria divisoria-colegiado">
          <p className="divisoria-titulo">COLEGIADO</p>
          {COLEGIADOS.map((c) => (
            <label key={c} className="divisoria-opcao">
              <input
                type="checkbox"
                checked={colegiados.includes(c)}
                onChange={(e) =>
                  setColegiados((atual) => (e.target.checked ? [...atual, c] : atual.filter((x) => x !== c)))
                }
              />
              {c}
            </label>
          ))}
          <p className="divisoria-nota">Nenhum marcado: todos.</p>
        </div>
        <div id="pop-lei" popover="auto" className="divisoria divisoria-lei">
          <p className="divisoria-titulo">LEI</p>
          {LEIS.map((l) => (
            <label key={l.valor} className="divisoria-opcao">
              <input type="radio" name="lei" checked={lei === l.valor} onChange={() => escolherLei(l.valor)} />
              {l.rotulo}
            </label>
          ))}
          <p className="divisoria-nota">Trechos marcados como das duas leis entram sempre.</p>
        </div>
        <div id="pop-modelo" popover="auto" className="divisoria divisoria-modelo">
          <p className="divisoria-titulo">MODELO</p>
          {MODELOS.map((m) => (
            <label key={`${m.provedor}-${m.modelo}`} className="divisoria-opcao">
              <input
                type="radio"
                name="modelo"
                checked={escolhaModelo.modelo === m.modelo && escolhaModelo.provedor === m.provedor}
                onChange={() => setEscolhaModelo(m)}
              />
              {m.rotulo}
            </label>
          ))}
          <p className="divisoria-nota">Usa as chaves do .env quando o provedor não for Ollama.</p>
        </div>

        <form className="pergunta" onSubmit={enviar} role="search">
          <label className="so-leitor" htmlFor="campo-pergunta">Pergunta</label>
          <textarea
            id="campo-pergunta"
            className="pergunta-campo"
            rows={1}
            value={pergunta}
            onChange={(e) => setPergunta(e.target.value)}
            onKeyDown={teclaNaPergunta}
            placeholder="Pergunte sobre licitações e contratos"
            maxLength={2000}
            autoComplete="off"
          />
          <button
            className={`consultar${carregando ? ' consultando' : ''}`}
            type="submit"
            disabled={carregando}
            aria-busy={carregando}
            aria-label={carregando ? 'Consultando' : 'Consultar'}
          >
            {carregando ? (
              <span className="spinner" aria-hidden="true" />
            ) : (
              <>
                CONSULTAR <span aria-hidden="true">→</span>
              </>
            )}
          </button>
        </form>

        <section className="acetato" aria-labelledby="titulo-resposta">
          <img className="acetato-folha" src="/plates/pergaminho-suave.png" alt="" />
          <div className="acetato-texto" ref={textoAcetato} onScroll={recalcularFios} aria-live="polite">
            <h2 id="titulo-resposta" className="resposta-titulo">RESPOSTA</h2>

            {estado.tipo === 'vazio' && (
              <>
                <p className="corpo">
                  Pergunte sobre licitações e contratos. A resposta aparece nesta folha, ligada por fios aos
                  trechos dos acórdãos de 2021 a 2026 que a sustentam.
                </p>
                <ul className="sugestoes">
                  {SUGESTOES.map((s) => (
                    <li key={s}>
                      <button type="button" onClick={() => { setPergunta(s); void consultar(s, lei) }}>
                        {s} <span className="sugestao-seta" aria-hidden="true">→</span>
                      </button>
                    </li>
                  ))}
                </ul>
              </>
            )}

            {estado.tipo === 'erro' && (
              <p className="corpo erro">{formatarMarkdown(estado.mensagem, 'erro')}</p>
            )}

            {carregando && paragrafos.length === 0 && !resposta?.resposta && estado.tipo !== 'erro' && (
              <p className="corpo" role="status">
                Consultando…
              </p>
            )}

            {resposta &&
              paragrafos.map((p, n) => {
                const principal = p.indices[0]
                const ligado = principal !== undefined && !carregando
                const estilo = ligado ? ({ '--cor': cor(principal) } as CSSProperties) : undefined
                return (
                  <p
                    key={n}
                    ref={(el) => {
                      if (el) paragrafosEl.current.set(n, el)
                      else paragrafosEl.current.delete(n)
                    }}
                    className={ligado ? `afirmacao${p.indices.includes(ativo ?? -1) ? ' acesa' : ''}` : 'corpo'}
                    style={estilo}
                    tabIndex={ligado ? 0 : undefined}
                    role={ligado ? 'button' : undefined}
                    aria-label={ligado ? `Ir ao trecho ${principal! + 1}` : undefined}
                    onMouseEnter={ligado ? () => ativar(principal) : undefined}
                    onMouseLeave={ligado ? () => setAtivo(null) : undefined}
                    onFocus={ligado ? () => ativar(principal) : undefined}
                    onBlur={ligado ? () => setAtivo(null) : undefined}
                    onClick={ligado ? () => irParaTrecho(principal) : undefined}
                    onKeyDown={
                      ligado
                        ? (e) => {
                            if (e.key === 'Enter' || e.key === ' ') {
                              e.preventDefault()
                              irParaTrecho(principal)
                            }
                          }
                        : undefined
                    }
                  >
                    {ligado && (
                      <span className="marcador">{p.indices.map((i) => `[${i + 1}]`).join('')} </span>
                    )}
                    {p.pedacos.map((x, k) =>
                      x.indice !== undefined ? (
                        <span
                          key={k}
                          className="cit"
                          style={{ '--cor': cor(x.indice) } as CSSProperties}
                          onClick={(e) => {
                            e.stopPropagation()
                            irParaTrecho(x.indice!)
                          }}
                        >
                          {formatarMarkdown(x.texto, `c${n}-${k}`)}
                        </span>
                      ) : x.semFonte ? (
                        <span key={k} className="cit sem-fonte">
                          {formatarMarkdown(x.texto, `s${n}-${k}`)}
                        </span>
                      ) : (
                        <span key={k}>{formatarMarkdown(x.texto, `t${n}-${k}`)}</span>
                      ),
                    )}
                  </p>
                )
              })}

            {semFonte.length > 0 && (
              <aside className="errata">
                <strong>ERRATA</strong>
                A resposta cita {semFonte.map((c) => c.acordao).join(', ')}, que{' '}
                {semFonte.length > 1 ? 'não estão' : 'não está'} entre os trechos recuperados. Confira antes de usar.
              </aside>
            )}
          </div>
        </section>

        <svg className="fios" aria-hidden="true" key={resposta ? resposta.pergunta + resposta.segundos_geracao : 'vazio'}>
          {fios.map((f, k) => (
            <g key={k} className={ativo === null ? '' : ativo === f.indice ? 'aceso' : 'apagado'} stroke={cor(f.indice)}>
              <path d={f.d} fill="none" pathLength={1} style={{ '--ordem': k } as CSSProperties} />
            </g>
          ))}
        </svg>

        <section
          className={`trechos${transborda ? ' transborda' : ''}${!temTrechos && !(carregando && !resposta?.trechos.length) ? ' sem-trechos' : ''}`}
          ref={painel}
          onScroll={recalcularFios}
          onAnimationEnd={recalcularFios}
          aria-label="Trechos recuperados"
          aria-busy={carregando && !temTrechos}
        >
          {carregando && !temTrechos ? (
            <div className="trechos-skeleton" role="status" aria-live="polite" aria-label="Carregando trechos">
              {[0, 1, 2].map((i) => (
                <div key={i} className="esqueleto-cartao" aria-hidden="true" style={{ '--ordem': i } as CSSProperties}>
                  <span className="esqueleto-linha esqueleto-titulo" />
                  <span className="esqueleto-linha esqueleto-meta" />
                  <span className="esqueleto-linha esqueleto-corpo" />
                  <span className="esqueleto-linha esqueleto-corpo curta" />
                </div>
              ))}
            </div>
          ) : temTrechos ? (
            <ol>
              {resposta!.trechos.map((t, i) => (
                <CartaoTrecho
                  key={`${t.acordao}-${t.data_sessao}-${i}`}
                  trecho={t}
                  indice={i}
                  ativo={ativo === i}
                  aberto={abertos.has(i)}
                  referencia={referenciaDe(i)}
                  onAlternar={() => alternar(i)}
                  onAtivar={ativar}
                  pontoRef={(el) => {
                    if (el) pontosEl.current.set(i, el)
                    else pontosEl.current.delete(i)
                  }}
                />
              ))}
            </ol>
          ) : (
            <div className="trechos-vazio-caixa" role="status">
              <p className="trechos-vazio">
                {resposta
                  ? 'Nenhum trecho recuperado nesta consulta.'
                  : 'Faça uma pesquisa para ver os trechos recuperados.'}
              </p>
            </div>
          )}
        </section>

        <nav className="abas" aria-label="Lei aplicada à consulta">
          {LEIS.map((l) => (
            <button
              key={l.valor}
              type="button"
              className={`aba aba-${l.valor.replace('.', '')}`}
              aria-pressed={lei === l.valor}
              onClick={() => escolherLei(l.valor)}
            >
              <span>{l.rotulo}</span>
            </button>
          ))}
        </nav>

        <p className="metricas" aria-live="polite">
          {exemplo
            ? 'DADOS ILUSTRATIVOS · NÃO SÃO ACÓRDÃOS REAIS'
            : resposta
              ? [
                  `${(resposta.provedor || '—').toUpperCase()} · ${(resposta.modelo || '—').toUpperCase()}`,
                  `BUSCA ${decimal(resposta.segundos_busca)} s`,
                  `GERAÇÃO ${decimal(resposta.segundos_geracao)} s`,
                  `TOTAL ${decimal(resposta.segundos_total ?? resposta.segundos_busca + resposta.segundos_geracao)} s`,
                  `${(resposta.tokens_entrada + resposta.tokens_saida).toLocaleString('pt-BR')} TOKENS`,
                  `${resposta.tokens_entrada.toLocaleString('pt-BR')}↑ ${resposta.tokens_saida.toLocaleString('pt-BR')}↓`,
                  resposta.tokens_por_segundo > 0
                    ? `${decimal(resposta.tokens_por_segundo)} TOK/s`
                    : null,
                  `${resposta.n_trechos ?? resposta.trechos.length} TRECHOS`,
                ]
                  .filter(Boolean)
                  .join(' · ')
              : saude === 'fora'
                ? 'API FORA DO AR · SUBA O UVICORN NA PORTA 8000'
                : saude?.pronto
                  ? `PRONTO · ${saude.modelo?.toUpperCase()} · VOTO E ACÓRDÃO · 2021–2026`
                  : 'VOTO E ACÓRDÃO · 2021–2026 · LICITAÇÕES E CONTRATOS'}
        </p>
      </div>
    </div>
  )
}

interface PropsTrecho {
  trecho: Trecho
  indice: number
  ativo: boolean
  aberto: boolean
  referencia: string
  onAlternar: () => void
  onAtivar: (i: number | null) => void
  pontoRef: (el: HTMLElement | null) => void
}

function CartaoTrecho({ trecho, indice, ativo, aberto, referencia, onAlternar, onAtivar, pontoRef }: PropsTrecho) {
  const lista = useMemo(() => frases(trecho.texto), [trecho.texto])
  const destaque = useMemo(() => melhorFrase(lista, referencia), [lista, referencia])
  const estilo = { '--cor': cor(indice), '--ordem': indice } as CSSProperties
  const idTexto = `trecho-texto-${indice}`
  return (
    <li
      className={`trecho${ativo ? ' ativo' : ''}${aberto ? ' aberto' : ''}`}
      style={estilo}
      onMouseEnter={() => onAtivar(indice)}
      onMouseLeave={() => onAtivar(null)}
    >
      <h3 className="trecho-titulo">
        <button type="button" onClick={onAlternar} aria-expanded={aberto} aria-controls={idTexto}>
          <span className="ponto" ref={pontoRef} aria-hidden="true" />
          {`[${indice + 1}] ${tituloDoAcordao(trecho.acordao)}`}
        </button>
      </h3>
      <p className="trecho-meta">
        {`Relator: ${nomeProprio(trecho.relator)}. Data: ${dataBR(trecho.data_sessao)}. ${trecho.secao}.`}
      </p>
      <p className="trecho-texto" id={idTexto}>
        {aberto
          ? lista.map((f, k) => (
              <span key={k}>
                {k === destaque && ativo ? (
                  <mark>{formatarMarkdown(f, `tr-${indice}-${k}`)}</mark>
                ) : (
                  formatarMarkdown(f, `tr-${indice}-${k}`)
                )}{' '}
              </span>
            ))
          : ativo
            ? <mark>{formatarMarkdown(lista[destaque] ?? '', `tr-${indice}-d`)}</mark>
            : formatarMarkdown(lista[destaque] ?? '', `tr-${indice}-d`)}
      </p>
    </li>
  )
}
