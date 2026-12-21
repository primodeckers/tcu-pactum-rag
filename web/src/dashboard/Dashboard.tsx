import {
  Children,
  isValidElement,
  useEffect,
  useState,
  type ReactElement,
  type ReactNode,
} from 'react'
import { Link } from 'react-router-dom'
import './Dashboard.css'
import { FAMILIAS_METRICA, type Metricas } from './tipos'

const fmt = (n: number) => n.toLocaleString('pt-BR')
const casas = (n: number | null | undefined, d: number) =>
  n == null
    ? '—'
    : n.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d })
const fmt1 = (n: number | null | undefined) => casas(n, 1)
const fmt2 = (n: number | null | undefined) => casas(n, 2)

const ROTULO_MODELO: Record<string, string> = {
  'sabia-4': 'Sabiá 4',
  'gpt-5.2': 'GPT 5.2',
  'qwen3:14b': 'Qwen 3 14B',
  'gemma2:9b': 'Gemma 2 9B',
  'gemma3:12b': 'Gemma 3 12B',
}
const modelo = (id: string) => ROTULO_MODELO[id] ?? id

const ROTULO_TIPO: Record<string, string> = {
  busca_direta: 'Busca direta',
  multi_hop: 'Multi-hop',
  evolucao: 'Evolução',
  premissa_falsa: 'Premissa falsa',
  sem_respaldo: 'Sem respaldo',
}

const ORDEM_TIPO = ['busca_direta', 'multi_hop', 'evolucao', 'premissa_falsa', 'sem_respaldo']

const EXEMPLO_TIPO: Record<string, string> = {
  busca_direta:
    'Queda de 0,06. O que foi escrito está no acórdão, e faltou um pedaço curto do enunciado. Exemplo, busca_direta-020, garantia da proposta: fidelidade 1,00 e correção factual 0,67. A resposta citou o Acórdão 1410/2026-Segunda Câmara e deixou de fora trechos do enunciado.',
  multi_hop:
    'Queda de 0,17, a maior. Cada frase acha apoio, e a resposta deixa de fora um dos acórdãos do gabarito. Exemplo, multi_hop-015, pagamento antecipado: fidelidade 1,00 e correção factual 0,67. Citou o Acórdão 2518/2022-Plenário e não trouxe o enunciado inteiro.',
  evolucao:
    'Queda de 0,02. As duas notas já nascem baixas: a frase escrita não está no enunciado, e o gabarito também não foi coberto. Exemplo, evolucao-005, credenciamento na passagem da 8.666 para a 14.133: fidelidade 0,14 e correção factual 0,00. A resposta disse que o entendimento se manteve e citou o Acórdão 1094/2021-Plenário.',
  premissa_falsa:
    'Sem queda: 0,81 e 0,81. O que foi escrito e o que o gabarito pede pesaram igual. Exemplo, premissa_falsa-001, Simples Nacional no BDI: as duas notas do par são 0,67. A resposta abre com “O TCU não autorizou” e cita o Acórdão 4668/2026-Segunda Câmara.',
  sem_respaldo:
    'Não há queda porque não há nota. Exemplo, sem_respaldo-001, pensão de filha de ex-combatente: a resposta é só “Não encontrei, nos acórdãos recuperados, fundamento para responder a esta pergunta.” Sem afirmação, os dois números ficam vazios.',
}

const ROTULO_FUNIL: Record<string, string> = {
  candidatos_v0: 'Candidatos',
  piloto_juiz_opus: 'Juiz Opus',
  juiz_opus: 'Juiz Opus',
  revisao_humana: 'Revisão',
  golden_piloto_v0: 'Publicados',
  ouro: 'Ouro',
  prata: 'Prata',
}

const EXPLICA_FUNIL: Record<string, string> = {
  candidatos_v0: 'Perguntas criadas',
  piloto_juiz_opus: 'Avaliadas por uma IA',
  juiz_opus: 'Avaliadas por uma IA',
  revisao_humana: 'Passaram por revisão humana',
  golden_piloto_v0: 'Aprovadas para o teste',
  ouro: 'Revisadas por pessoa e aprovadas',
  prata: 'Aprovadas só pela IA',
}

const PUBLICADO = new Set(['golden_piloto_v0', 'ouro', 'prata'])

function Quadrante({ id, titulo, sub, children, nota }: {
  id: string
  titulo: string
  sub: string
  children: ReactNode
  nota?: ReactNode
}) {
  return (
    <section className={`quad quad-${id}`} aria-labelledby={`q-${id}`}>
      <div className="quad-dentro">
        <header className="quad-topo">
          <h2 id={`q-${id}`}>{titulo}</h2>
          <p>{sub}</p>
        </header>
        <div className="quad-corpo">{children}</div>
        {nota ? <p className="quad-nota">{nota}</p> : null}
      </div>
    </section>
  )
}

function Painel({ dados }: { dados: Metricas }) {
  const { golden: g, experimentos: e } = dados
  const funil = g.funil.filter((p) => p.etapa in ROTULO_FUNIL)
  const base = Math.max(...funil.map((p) => p.n), 1)
  const candidatos = e.ragas?.[0]
  const pares = e.ragas_geradores
  const juiz = e.geradores_ouro ?? e.geradores
  const topo = e.comparacoes_ouro?.[0]
  const truncados = new Set(pares?.modelos.filter((m) => !m.comparavel).map((m) => m.gerador))
  const comNota = [...(juiz?.modelos ?? [])]
    .filter((m) => m.nota_juiz != null)
    .sort(
      (a, b) =>
        Number(truncados.has(a.modelo)) - Number(truncados.has(b.modelo)) ||
        (b.nota_juiz ?? 0) - (a.nota_juiz ?? 0),
    )
  const ouro = e.recuperacao_golden?.ouro
  const prata = e.recuperacao_golden?.prata
  const prod = ouro
    ? { k: ouro.k_chunks, metricas: ouro.metricas.producao }
    : e.recuperacao?.producao
  const pct = (chave: string) => Math.round((prod?.metricas[chave] ?? 0) * 100)
  const emDez = (chave: string) => Math.round((prod?.metricas[chave] ?? 0) * 10)
  const v0 = g.v0

  return (
    <main className="cruz">
      <Quadrante
        id="funil"
        titulo="Golden"
        sub="Golden: as perguntas com gabarito, usadas na prova"
        nota={
          v0
            ? `${fmt(v0.rejeitados)} recusadas na revisão. Na amostra de ${v0.amostra_prata.n} da prata: ${v0.amostra_prata.rejeitar} recusadas, ${v0.amostra_prata.editar} corrigidas. Revisão: ${g.revisor}.`
            : `${fmt(g.rejeitados)} recusadas. Revisão: ${g.revisor}. Meta: cerca de 100 até 08/01/2027.`
        }
      >
        <ol className="funil">
          {funil.map((p) => (
            <li key={p.etapa} className={PUBLICADO.has(p.etapa) ? 'publicado' : undefined}>
              <span className="rotulo">
                {ROTULO_FUNIL[p.etapa]}
                <small>{EXPLICA_FUNIL[p.etapa]}</small>
              </span>
              <span className="trilho" aria-hidden="true">
                <span style={{ width: `${(p.n / base) * 100}%` }} />
              </span>
              <span className="numero">{fmt(p.n)}</span>
            </li>
          ))}
        </ol>
      </Quadrante>

      <Quadrante
        id="ragas"
        titulo="RAGAS"
        sub="Nota de 0 a 1. Quanto mais perto de 1, melhor"
        nota={
          <>
            <b>Fidelidade:</b> não inventou. <b>Correção:</b> acertou e não omitiu.
            Gemma 2 leu cerca de 4 mil tokens (janela de 8.192): não compare.
          </>
        }
      >
        <div className="series">
          {candidatos ? (
            <div className="serie serie-153">
              <h3>{fmt(candidatos.n)} candidatos, {modelo(candidatos.gerador)}, sem busca</h3>
              <dl>
                <div>
                  <dt>Fidelidade</dt>
                  <dd>{fmt2(candidatos.fidelidade)}</dd>
                  <dd className="explica">Quanto do que o modelo escreveu está na fonte.</dd>
                </div>
                <div>
                  <dt>Correção factual</dt>
                  <dd>{fmt2(candidatos.correcao_factual)}</dd>
                  <dd className="explica">Quanto bate com a resposta esperada.</dd>
                </div>
              </dl>
            </div>
          ) : null}
          {pares ? (
            <div className="serie">
              <h3>{fmt(pares.pares)} pares do Golden, busca K = 30</h3>
              <table>
                <thead>
                  <tr>
                    <th scope="col">Modelo</th>
                    <th scope="col">Fidelidade</th>
                    <th scope="col">Correção</th>
                  </tr>
                </thead>
                <tbody>
                  {pares.modelos.map((m) => (
                    <tr key={m.gerador} className={m.comparavel ? undefined : 'truncado'}>
                      <th scope="row">
                        {modelo(m.gerador)}
                        {m.comparavel ? null : <span className="selo">Contexto truncado</span>}
                      </th>
                      <td>{fmt2(m.fidelidade)}</td>
                      <td>{fmt2(m.correcao_factual)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : null}
        </div>
      </Quadrante>

      <Quadrante
        id="juiz"
        titulo="Nota do juiz"
        sub={
          e.geradores_ouro
            ? `${fmt(e.geradores_ouro.n_pares)} pares ouro. 10 é certa, 0 é inventada. O juiz não sabe qual modelo respondeu`
            : 'IA corrigiu: 10 é certa, 0 é inventada. Fonte = acórdão citado'
        }
        nota={
          e.geradores_ouro && topo ? (
            <>
              {modelo(topo.a)} e {modelo(topo.b)} empatam: diferença {fmt2(topo.diferenca)}, intervalo de{' '}
              {fmt2(topo.ic95[0])} a {fmt2(topo.ic95[1])}. Juiz {e.geradores_ouro.juiz}, da OpenAI: pode
              favorecer o GPT.
            </>
          ) : undefined
        }
      >
        <ol className="notas">
          {comNota.map((m) => (
            <li key={m.modelo} className={truncados.has(m.modelo) ? 'truncado' : undefined}>
              <span className="rotulo">
                {modelo(m.modelo)}
                {truncados.has(m.modelo) ? (
                  <small className="selo">Texto cortado: não compare</small>
                ) : m.revocacao_citacao == null ? null : (
                  <small>Das fontes certas, indicou {Math.round(m.revocacao_citacao * 100)}%</small>
                )}
              </span>
              <span className="trilho" aria-hidden="true">
                <span style={{ width: `${(m.nota_juiz ?? 0) * 10}%` }} />
              </span>
              <span className="numero">{fmt1(m.nota_juiz)}</span>
            </li>
          ))}
        </ol>
      </Quadrante>

      <Quadrante
        id="busca"
        titulo="Busca"
        sub={
          ouro
            ? `${fmt(ouro.n)} pares ouro, medido no acórdão. ${prod?.k ?? 30} trechos`
            : `Piloto de ${fmt(e.recuperacao?.n ?? 0)} pares, medido no acórdão. K = ${prod?.k ?? 30}`
        }
        nota={
          ouro ? (
            <>
              {prata ? `Prata (${fmt(prata.n)} pares): Recall@30 ${fmt2(prata.metricas.producao['recall@30'])}. ` : null}
              <b>Evolução:</b> o acórdão antigo ficou fora em {ouro.evolucao_incompletos} de{' '}
              {ouro.evolucao_n} pares.
            </>
          ) : undefined
        }
      >
        {prod ? (
          <div className="busca">
            <dl className="busca-alta">
              <div>
                <dt>Recall@30</dt>
                <dd>{fmt2(prod.metricas['recall@30'])}</dd>
                <dd className="explica">Dos acórdãos certos, {pct('recall@30')}% apareceram na busca, olhando 30 resultados.</dd>
              </div>
              <div>
                <dt>Hit@30</dt>
                <dd>{fmt2(prod.metricas['hit@30'])}</dd>
                <dd className="explica">Em {emDez('hit@30')} de cada 10 perguntas veio pelo menos um acórdão certo.</dd>
              </div>
            </dl>
            <dl className="busca-baixa">
              <div>
                <dt>Recall@10</dt>
                <dd>{fmt2(prod.metricas['recall@10'])}</dd>
                <dd className="explica">Nos 10 primeiros: {pct('recall@10')}% dos certos.</dd>
              </div>
              <div>
                <dt>Hit@10</dt>
                <dd>{fmt2(prod.metricas['hit@10'])}</dd>
                <dd className="explica">Nos 10 primeiros: {emDez('hit@10')} de 10 perguntas.</dd>
              </div>
              <div>
                <dt>MRR</dt>
                <dd>{fmt2(prod.metricas.mrr)}</dd>
                <dd className="explica">Posição do 1º certo. 1 é sempre no topo.</dd>
              </div>
            </dl>
          </div>
        ) : (
          <p className="vazio">{e.estagio1}</p>
        )}
      </Quadrante>
    </main>
  )
}

function Tabela({ titulo, colunas, linhas }: {
  titulo: string
  colunas: string[]
  linhas: ReactNode[][]
}) {
  return (
    <section>
      <h2>{titulo}</h2>
      <table>
        <thead>
          <tr>
            {colunas.map((c) => (
              <th key={c} scope="col">{c}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {linhas.map((linha, i) => (
            <tr key={i}>
              {linha.map((celula, j) => (
                <td key={j} data-coluna={colunas[j]}>{celula}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  )
}

function Abas({ children }: { children: ReactNode }) {
  const [aba, setAba] = useState(0)
  const tabelas = Children.toArray(children).filter(isValidElement) as ReactElement<{
    titulo: string
  }>[]

  return (
    <main className="detalhes">
      <nav className="det-abas" aria-label="Detalhes">
        {tabelas.map((t, i) => (
          <button key={t.props.titulo} type="button" aria-pressed={i === aba} onClick={() => setAba(i)}>
            {t.props.titulo}
          </button>
        ))}
      </nav>
      <div className="aba-conteudo" key={aba} tabIndex={0}>
        {tabelas[aba]}
      </div>
    </main>
  )
}

function Detalhes({ dados }: { dados: Metricas }) {
  const { corpus: c, arquitetura: a, golden: g, juiz_opus: j, experimentos: e } = dados
  const rec = e.recuperacao
  const porTipo = [...(e.ragas?.[0]?.por_tipo ?? [])].sort(
    (x, y) => ORDEM_TIPO.indexOf(x.tipo) - ORDEM_TIPO.indexOf(y.tipo),
  )
  const rg = e.recuperacao_golden
  const ROTA: Record<string, string> = {
    producao: 'produção, 30 trechos',
    sem_rerank: 'sem reranker',
    rerank_50: 'com 50 trechos',
  }
  const niveis = (['ouro', 'prata'] as const).flatMap((nivel) => {
    const r = rg?.[nivel]
    return r ? [[nivel, r] as const] : []
  })
  const corridas = rec
    ? ([
        ['Baseline', rec.baseline],
        ['Expansão', rec.expansao],
        [`Rerank top ${rec.pool_rerank ?? 30}`, rec.rerank],
        ['Produção', rec.producao?.metricas],
      ] as const)
    : []

  return (
    <Abas>
      <Tabela
        titulo="RAGAS por tipo, candidatos do Qwen"
        colunas={['Tipo', 'Fidelidade', 'Correção factual', 'Com nota', 'O que a queda significa']}
        linhas={porTipo.map((t) => [
          ROTULO_TIPO[t.tipo] ?? t.tipo,
          fmt2(t.fidelidade),
          fmt2(t.correcao_factual),
          `${t.avaliados} de ${t.n}`,
          EXEMPLO_TIPO[t.tipo] ?? '',
        ])}
      />
      {e.geradores_ouro ? (
        <Tabela
          titulo={`Geradores nos ${e.geradores_ouro.n_pares} ouro`}
          colunas={['Modelo', 'Nota', 'Busca direta', 'Multi-hop', 'Evolução', 'Premissa falsa', 'Citação', 'Latência']}
          linhas={[...e.geradores_ouro.modelos]
            .sort((a, b) => (b.nota_juiz ?? 0) - (a.nota_juiz ?? 0))
            .map((m) => [
              modelo(m.modelo),
              fmt1(m.nota_juiz),
              fmt1(m.nota_por_tipo?.busca_direta),
              fmt1(m.nota_por_tipo?.multi_hop),
              fmt1(m.nota_por_tipo?.evolucao),
              fmt1(m.nota_por_tipo?.premissa_falsa),
              `${fmt2(m.precisao_citacao)} / ${fmt2(m.revocacao_citacao)}`,
              m.latencia_s == null ? '—' : `${fmt1(m.latencia_s)} s`,
            ])}
        />
      ) : null}
      {e.comparacoes_ouro?.length ? (
        <Tabela
          titulo="Diferença de nota"
          colunas={['Comparação', 'Pares', 'Diferença', 'Intervalo de 95%', 'Leitura']}
          linhas={e.comparacoes_ouro.map((c) => [
            `${modelo(c.a)} − ${modelo(c.b)}`,
            fmt(c.n),
            fmt2(c.diferenca),
            `${fmt2(c.ic95[0])} a ${fmt2(c.ic95[1])}`,
            c.ic95[0] > 0 ? 'diferença real' : 'empate',
          ])}
        />
      ) : null}
      {e.juiz_piloto_comparado?.length ? (
        <Tabela
          titulo="Juiz antigo e novo"
          colunas={['Modelo', 'Opus, 240 caracteres', `${e.geradores_ouro?.juiz ?? 'Novo'}, trechos inteiros`]}
          linhas={e.juiz_piloto_comparado.map((j) => [modelo(j.modelo), fmt1(j.opus_antigo), fmt1(j.novo)])}
        />
      ) : null}
      <Tabela
        titulo="Geradores nos 10 pares"
        colunas={['Modelo', 'Precisão', 'Revocação', 'Latência', 'Par mais baixo do juiz']}
        linhas={(e.geradores?.modelos ?? []).map((m) => [
          modelo(m.modelo),
          fmt2(m.precisao_citacao),
          fmt2(m.revocacao_citacao),
          m.latencia_s == null ? '—' : `${fmt1(m.latencia_s)} s`,
          m.exemplo_pior
            ? `${m.exemplo_pior.id}, nota ${m.exemplo_pior.nota}. ${m.exemplo_pior.motivo}`
            : '—',
        ])}
      />
      {niveis.length ? (
        <Tabela
          titulo="Busca no Golden"
          colunas={['Corrida', 'Pares', 'Recall@10', 'Hit@10', 'Recall@30', 'Hit@30', 'MRR']}
          linhas={niveis.flatMap(([nivel, r]) =>
            (['producao', 'sem_rerank', 'rerank_50'] as const).map((rota) => {
              const m = r.metricas[rota]
              return [
                `${nivel === 'ouro' ? 'Ouro' : 'Prata'}, ${ROTA[rota]}`,
                fmt(r.n),
                fmt2(m['recall@10']),
                fmt2(m['hit@10']),
                fmt2(m['recall@30']),
                fmt2(m['hit@30']),
                fmt2(m.mrr),
              ]
            }),
          )}
        />
      ) : null}
      {niveis.length ? (
        <Tabela
          titulo="Busca por tipo"
          colunas={['Nível', 'Tipo', 'Pares', 'Recall@10', 'Recall@30', 'Hit@30', 'MRR']}
          linhas={niveis.flatMap(([nivel, r]) =>
            Object.entries(r.por_tipo)
              .sort(([a], [b]) => ORDEM_TIPO.indexOf(a) - ORDEM_TIPO.indexOf(b))
              .map(([tipo, m]) => [
                nivel === 'ouro' ? 'Ouro' : 'Prata',
                ROTULO_TIPO[tipo] ?? tipo,
                fmt(m.n),
                fmt2(m['recall@10']),
                fmt2(m['recall@30']),
                fmt2(m['hit@30']),
                fmt2(m.mrr),
              ]),
          )}
        />
      ) : null}
      <Tabela
        titulo="Recuperação no piloto"
        colunas={['Corrida', 'Recall@10', 'Hit@10', 'Recall@20', 'Recall@30', 'Hit@30', 'MRR']}
        linhas={corridas.flatMap(([nome, m]) =>
          m
            ? [[
                nome,
                fmt2(m['recall@10']),
                fmt2(m['hit@10']),
                fmt2(m['recall@20']),
                fmt2(m['recall@30']),
                fmt2(m['hit@30']),
                fmt2(m.mrr),
              ]]
            : [],
        )}
      />
      {rec ? (
        <Tabela
          titulo="Multi-hop: posição do acórdão do gabarito"
          colunas={['Par', 'Acórdão', 'Baseline', 'Expansão', 'Rerank', 'Produção']}
          linhas={rec.multi_hop.flatMap((item) =>
            item.gabarito.map((alvo) => [
              item.id,
              alvo.chave,
              alvo.base,
              alvo.exp,
              alvo.rerank ?? '—',
              rec.producao?.multi_hop
                .find((p) => p.id === item.id)
                ?.gabarito.find((p) => p.chave === alvo.chave)?.pos ?? '—',
            ]),
          )}
        />
      ) : null}
      <Tabela
        titulo="Juiz no Golden"
        colunas={['Medida', 'Valor']}
        linhas={[
          ['Modelo', j.modelo],
          ['Pares julgados', fmt(j.n)],
          [
            'Vereditos',
            `aceita ${j.veredictos.aceita ?? 0} · rejeita ${j.veredictos.rejeita ?? 0} · dúvida ${j.veredictos.duvida ?? 0}`,
          ],
          ['Nota média', fmt1(j.nota_media)],
          ['Tokens', `${fmt(j.tokens_entrada.soma)} de entrada · ${fmt(j.tokens_saida.soma)} de saída`],
          ['Velocidade', `${fmt1(j.tok_s_saida_approx)} tok/s · mediana ${fmt1(j.latencia_s.p50)} s`],
          ['Custo', `US$ ${fmt2(j.custo_usd_approx)}`],
          [
            'Decisões da revisão',
            `manter ${g.decisoes_revisao.manter ?? 0} · editar ${g.decisoes_revisao.editar ?? 0} · rejeitar ${g.decisoes_revisao.rejeitar ?? 0}`,
          ],
          ...(e.revalidacao_juiz
            ? [[
                'Juiz de novo',
                `${e.revalidacao_juiz.mudaram_n} mudaram · dúvida ${e.revalidacao_juiz.duvida} · ${e.revalidacao_juiz.mudaram
                  .map((m) => `${m.id} ${m.anterior}→${m.novo}`)
                  .join(' · ')}`,
              ]]
            : []),
        ]}
      />
      <Tabela
        titulo="Arquitetura"
        colunas={['Peça', 'Configuração']}
        linhas={[
          ['Corpus', `${fmt(c.acordaos)} acórdãos, ${c.periodo}, ${fmt(c.chunks_indexados)} chunks`],
          ['Chunking', `${a.chunking} ${a.tamanho}/${a.sobreposicao}`],
          ['Busca', `${a.variante}, k ${a.k} de ${a.k_candidatos}`],
          ['Embedding', c.embedding],
          ['Reranker', c.reranker],
          ['Seções', a.filtros_fixos_secoes.join(' e ')],
          ['Máquina', a.hardware],
        ]}
      />
      <Tabela
        titulo="Origem das métricas"
        colunas={['Origem', 'Métrica', 'Estado', 'Como se mede']}
        linhas={FAMILIAS_METRICA.flatMap((familia) =>
          familia.itens.map((item) => [
            familia.titulo,
            item.nome,
            familia.id === 'ragas' && e.ragas?.length ? 'medida' : item.estado,
            familia.id === 'ragas' && e.ragas?.length
              ? item.nome === 'Fidelidade'
                ? 'O Opus marca 1 se a frase da resposta se infere direto do enunciado e 0 se não. A nota do par é a fração de 1.'
                : 'Também cobra as frases do enunciado que a resposta deixou de fora.'
              : item.papel,
          ]),
        )}
      />
    </Abas>
  )
}

export default function Dashboard() {
  const [dados, setDados] = useState<Metricas | null>(null)
  const [erro, setErro] = useState<string | null>(null)
  const [detalhes, setDetalhes] = useState(false)

  useEffect(() => {
    let vivo = true
    fetch('/metricas.json', { cache: 'no-store' })
      .then(async (r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`)
        return r.json() as Promise<Metricas>
      })
      .then((m) => {
        if (vivo) setDados(m)
      })
      .catch((e: unknown) => {
        if (vivo) setErro(e instanceof Error ? e.message : String(e))
      })
    return () => {
      vivo = false
    }
  }, [])

  return (
    <div className="dash">
      <header className="dash-topo">
        <h1>TCU-PACTUM</h1>
        {dados ? (
          <p>
            {fmt(dados.corpus.acordaos)} acórdãos, {dados.corpus.periodo}. Retrato de{' '}
            {dados.gerado_em.split('-').reverse().join('/')}.
          </p>
        ) : null}
        <nav>
          {dados ? (
            <button type="button" aria-pressed={detalhes} onClick={() => setDetalhes(!detalhes)}>
              {detalhes ? 'Voltar aos quadrantes' : 'Ver detalhes'}
            </button>
          ) : null}
          <Link to="/">Consulta</Link>
        </nav>
      </header>
      {erro ? (
        <p className="dash-aviso erro" role="alert">
          Não foi possível carregar as métricas ({erro}). Recarregue a página.
        </p>
      ) : !dados ? (
        <p className="dash-aviso">Carregando métricas…</p>
      ) : detalhes ? (
        <Detalhes dados={dados} />
      ) : (
        <Painel dados={dados} />
      )}
    </div>
  )
}
