import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import './Dashboard.css'
import { FAMILIAS_METRICA, type Metricas } from './tipos'

const fmt = (n: number) => n.toLocaleString('pt-BR')
const fmt1 = (n: number) =>
  n.toLocaleString('pt-BR', { minimumFractionDigits: 1, maximumFractionDigits: 1 })
const fmt2 = (n: number) =>
  n.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })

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
  revisao_humana: 'Revisão',
  golden_piloto_v0: 'Publicados',
}

export default function Dashboard() {
  const [dados, setDados] = useState<Metricas | null>(null)
  const [erro, setErro] = useState<string | null>(null)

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

  if (erro) {
    return (
      <div className="dash">
        <article className="dash-folha">
          <p className="dash-erro">Não foi possível carregar as métricas. {erro}</p>
          <Link className="dash-nav" to="/">Consulta</Link>
        </article>
      </div>
    )
  }

  if (!dados) {
    return (
      <div className="dash">
        <article className="dash-folha">
          <p className="dash-carregando">Carregando métricas…</p>
        </article>
      </div>
    )
  }

  const { corpus: c, arquitetura: a, golden: g, juiz_opus: j, smokes, experimentos: e } = dados
  const rec = e.recuperacao
  const barras = g.funil.filter((p) => p.etapa in ROTULO_FUNIL)
  const base = Math.max(...barras.map((p) => p.n), 1)
  const gemma = smokes.find((s) => s.modelo === 'gemma2:9b')

  return (
    <div className="dash">
      <article className="dash-folha">
        <header className="folha-topo">
          <h1 className="dash-marca">TCU-PACTUM</h1>
          <Link className="dash-nav" to="/">Consulta</Link>
        </header>

        <p className="hero">
          <span className="hero-numero">{fmt(c.acordaos)}</span>
          <span className="hero-rotulo">Acórdãos no índice · {c.periodo}</span>
        </p>

        <dl className="razao">
          <div>
            <dt>Chunks</dt>
            <dd>{fmt(c.chunks_indexados)}</dd>
          </div>
          <div>
            <dt>Publicados</dt>
            <dd>{fmt(g.publicados)}</dd>
          </div>
          <div>
            <dt>Juiz</dt>
            <dd>{fmt(j.n)}</dd>
          </div>
          <div>
            <dt>Latência</dt>
            <dd>{fmt1(j.latencia_s.media)} s</dd>
          </div>
        </dl>

        {rec?.producao ? (
          <p className="linha-ficha">
            Produção {rec.producao.variante} · k {rec.producao.k} · {rec.producao.reranker} · sem
            expansão · Recall@30{' '}
            <span className="ficha-num">{fmt2(rec.producao.metricas['recall@30'])}</span>
            {' '}Hit@30 <span className="ficha-num">{fmt2(rec.producao.metricas['hit@30'])}</span>
          </p>
        ) : null}
        {e.revalidacao_juiz ? (
          <p className="linha-ficha">
            Juiz de novo: {e.revalidacao_juiz.mudaram_n} mudaram · dúvida {e.revalidacao_juiz.duvida}{' '}
            · funil {e.revalidacao_juiz.funil}
            {e.revalidacao_juiz.mudaram.map((m) => (
              <span key={m.id}>
                {' '}· {m.id} {m.anterior}→{m.novo}
              </span>
            ))}
          </p>
        ) : null}

        <section className="bloco" aria-labelledby="sec-funil">
          <h2 id="sec-funil">Funil Golden</h2>
          <ol className="barras">
            {barras.map((passo) => {
              const publicado = passo.etapa === 'golden_piloto_v0'
              const largura = `${Math.max(6, (passo.n / base) * 100)}%`
              return (
                <li key={passo.etapa}>
                  <span className="barra-rotulo">{ROTULO_FUNIL[passo.etapa]}</span>
                  <span className="barra-trilho">
                    <span
                      className={publicado ? 'barra destaque' : 'barra'}
                      style={{ width: largura }}
                    />
                  </span>
                  <span className="barra-n">{fmt(passo.n)}</span>
                </li>
              )
            })}
          </ol>
          <p className="linha-ficha">
            Rejeitados {fmt(g.rejeitados)} · manter {g.decisoes_revisao.manter ?? 0} · editar{' '}
            {g.decisoes_revisao.editar ?? 0} · rejeitar {g.decisoes_revisao.rejeitar ?? 0}
            <span className="ficha-nome"> · {g.revisor}</span>
          </p>
        </section>

        <section className="bloco" aria-labelledby="sec-juiz">
          <h2 id="sec-juiz">Juiz {j.modelo}</h2>
          <dl className="razao razao-miuda">
            <div>
              <dt>Entrada</dt>
              <dd>{fmt(j.tokens_entrada.soma)}</dd>
            </div>
            <div>
              <dt>Saída</dt>
              <dd>{fmt(j.tokens_saida.soma)}</dd>
            </div>
            <div>
              <dt>Tok/s</dt>
              <dd>{fmt1(j.tok_s_saida_approx)}</dd>
            </div>
            <div>
              <dt>Nota</dt>
              <dd>{fmt1(j.nota_media)}</dd>
            </div>
            <div>
              <dt>Custo</dt>
              <dd>US$ {fmt1(j.custo_usd_approx)}</dd>
            </div>
          </dl>
          <p className="linha-ficha">
            Aceita {j.veredictos.aceita ?? 0} · rejeita {j.veredictos.rejeita ?? 0} · dúvida{' '}
            {j.veredictos.duvida ?? 0} · p50 {fmt1(j.latencia_s.p50)} s
          </p>
        </section>

        <section className="bloco" aria-labelledby="sec-smokes">
          <h2 id="sec-smokes">Geradores</h2>
          <p className="linha-ui">
            O número do Qwen, do Sabiá e do GPT é a nota média do juiz, de 0 a 10, nos 10 pares. O
            Gemma continua no smoke.
          </p>
          <ul className="ficha">
            {smokes.map((s) => (
              <li key={`${s.provedor}-${s.modelo}`}>
                <span className="ficha-nome">{s.modelo}</span>
                <span className="ficha-num">
                  {s.nota_juiz != null
                    ? fmt1(s.nota_juiz)
                    : s.tok_s != null
                      ? `${s.tok_s} tok/s`
                      : s.status.replace('_', ' ')}
                </span>
                <span className="ficha-nota">
                  {s.modelo === 'gemma2:9b' ? 'Contexto truncado. ' : ''}
                  {s.nota}
                </span>
              </li>
            ))}
          </ul>
          {gemma?.tokens_saida != null ? (
            <p className="linha-ficha">
              Gemma {gemma.tokens_saida} tok · ~{gemma.segundos_approx} s · {gemma.n_trechos} trechos
            </p>
          ) : null}
        </section>

        <section className="bloco" aria-labelledby="sec-arq">
          <h2 id="sec-arq">Arquitetura</h2>
          <p className="linha-ui">
            {a.chunking} {a.tamanho}/{a.sobreposicao} · {a.variante} · k {a.k}/{a.k_candidatos} ·{' '}
            {a.filtros_fixos_secoes.join(' · ')} · {a.hardware} · {c.embedding}
          </p>
        </section>

        <section className="bloco" aria-labelledby="sec-origem">
          <h2 id="sec-origem">Origem das métricas</h2>
          {FAMILIAS_METRICA.map((familia) => (
            <div key={familia.id}>
              <h3 className="origem-titulo">{familia.titulo}</h3>
              <p className="linha-ui">
                {familia.id === 'ragas' && e.ragas?.length
                  ? 'A régua de cada frase é 0 ou 1. O Opus marca 1 se a frase se infere direto do enunciado e 0 se não se infere. A nota do par é a fração de 1: duas frases certas em três dão 0,67. Fidelidade usa só as frases da resposta. Correção factual também cobra as frases do enunciado que a resposta deixou de fora, e por isso o segundo número desce. 1,00 é todas. 0,00 é nenhuma.'
                  : familia.entra}
              </p>
              {familia.id === 'ragas' && e.ragas?.length ? (
                <ul className="ficha ficha-origem ficha-ragas">
                  <li className="ficha-cabeca">
                    <span className="ficha-nome">Par</span>
                    <span className="ficha-col">
                      <span className="ficha-col-nome">Fidelidade</span>
                      <span className="ficha-col-regua">
                        Fração das frases da resposta que o juiz achou no enunciado
                      </span>
                    </span>
                    <span className="ficha-col">
                      <span className="ficha-col-nome">Correção factual</span>
                      <span className="ficha-col-regua">
                        Também cobra o pedaço do enunciado que a resposta omitiu
                      </span>
                    </span>
                    <span className="ficha-nota">O que a queda significa</span>
                  </li>
                  {e.ragas.map((g) => (
                    <li key={g.gerador}>
                      <span className="ficha-nome">{g.gerador}</span>
                      <span className="ficha-num">
                        {g.fidelidade == null ? '—' : fmt2(g.fidelidade)}
                      </span>
                      <span className="ficha-num">
                        {g.correcao_factual == null ? '—' : fmt2(g.correcao_factual)}
                      </span>
                      <span className="ficha-nota">
                        Queda de 0,07 no conjunto. O que o {g.gerador} escreveu está, em média, no
                        enunciado, e falta um pedaço do gabarito. Juiz {g.juiz}. {g.avaliados} de{' '}
                        {g.n} entram na média. {g.abstencoes} abstenções ficam de fora.
                      </span>
                    </li>
                  ))}
                </ul>
              ) : null}
              {familia.id === 'ragas' && e.ragas?.some((g) => g.por_tipo?.length) ? (
                <ul className="ficha ficha-origem ficha-ragas ficha-tipo">
                  {e.ragas.flatMap((g) =>
                    [...(g.por_tipo ?? [])]
                      .sort(
                        (a, b) =>
                          (ORDEM_TIPO.indexOf(a.tipo) + 1 || 99) -
                          (ORDEM_TIPO.indexOf(b.tipo) + 1 || 99),
                      )
                      .map((t) => (
                        <li key={`${g.gerador}-${t.tipo}`}>
                          <span className="ficha-nome">{ROTULO_TIPO[t.tipo] ?? t.tipo}</span>
                          <span className="ficha-num">
                            {t.fidelidade == null ? '—' : fmt2(t.fidelidade)}
                          </span>
                          <span className="ficha-num">
                            {t.correcao_factual == null ? '—' : fmt2(t.correcao_factual)}
                          </span>
                          <span className="ficha-nota">
                            {t.avaliados} de {t.n} com nota.
                            {EXEMPLO_TIPO[t.tipo] ? ` ${EXEMPLO_TIPO[t.tipo]}` : ''}
                          </span>
                        </li>
                      )),
                  )}
                </ul>
              ) : (
                <ul className="ficha ficha-origem">
                  {familia.itens.map((item) => (
                    <li key={item.nome}>
                      <span className="ficha-nome">{item.nome}</span>
                      <span className="ficha-num">{item.estado}</span>
                      <span className="ficha-nota">{item.papel}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          ))}
        </section>

        {e.ragas_geradores?.modelos?.length ? (
          <section className="bloco" aria-labelledby="sec-ragas-geradores">
            <h2 id="sec-ragas-geradores">RAGAS nos 10 pares</h2>
            <p className="linha-ui">
              O Golden piloto tem 10 pares, não 30. Sabiá, GPT e Qwen foram medidos nos 30 chunks.
              O Gemma está marcado como contexto truncado: janela de 8.192 tokens, entrada de cerca
              de 4 mil, e a fidelidade dele não se compara com a dos outros.
            </p>
            <ul className="ficha ficha-origem ficha-ragas">
              <li className="ficha-cabeca">
                <span className="ficha-nome">Modelo</span>
                <span className="ficha-col">
                  <span className="ficha-col-nome">Fidelidade</span>
                </span>
                <span className="ficha-col">
                  <span className="ficha-col-nome">Correção factual</span>
                </span>
                <span className="ficha-nota">Contexto</span>
              </li>
              {e.ragas_geradores.modelos.map((modelo) => (
                <li key={modelo.gerador}>
                  <span className="ficha-nome">{modelo.gerador}</span>
                  <span className="ficha-num">
                    {modelo.fidelidade == null ? '—' : fmt2(modelo.fidelidade)}
                  </span>
                  <span className="ficha-num">
                    {modelo.correcao_factual == null ? '—' : fmt2(modelo.correcao_factual)}
                  </span>
                  <span className="ficha-nota">
                    {modelo.comparavel
                      ? `30 chunks. ${modelo.avaliados} de ${modelo.n} com nota.`
                      : `Contexto truncado. ${modelo.nota}`}
                  </span>
                </li>
              ))}
            </ul>
          </section>
        ) : null}

        {e.geradores?.modelos?.length ? (
          <section className="bloco" aria-labelledby="sec-geradores">
            <h2 id="sec-geradores">Nota do juiz nos 10 pares</h2>
            <p className="linha-ui">
              Uma chamada do Opus por resposta, nas 30 do Qwen, do Sabiá e do GPT. A régua é 0 a 10.
              10 é resposta sustentada, com a citação certa. 0 é tese inventada ou premissa falsa
              confirmada. Não é a fração 0 ou 1 do RAGAS. Custo US${' '}
              {fmt2(e.geradores.custo_juiz_usd)}.
            </p>
            <ul className="ficha ficha-origem">
              <li className="ficha-cabeca">
                <span className="ficha-nome">Modelo</span>
                <span className="ficha-num">Nota</span>
                <span className="ficha-nota">Citação, tempo e o par mais baixo</span>
              </li>
              {e.geradores.modelos.map((modelo) => (
                <li key={modelo.modelo}>
                  <span className="ficha-nome">{modelo.modelo}</span>
                  <span className="ficha-num">
                    {modelo.nota_juiz == null ? '—' : fmt1(modelo.nota_juiz)}
                  </span>
                  <span className="ficha-nota">
                    Precisão {modelo.precisao_citacao == null ? '—' : fmt2(modelo.precisao_citacao)}
                    {' · '}revocação{' '}
                    {modelo.revocacao_citacao == null ? '—' : fmt2(modelo.revocacao_citacao)}
                    {' · '}
                    {modelo.latencia_s == null ? '—' : fmt1(modelo.latencia_s)} s.
                    {modelo.exemplo_pior
                      ? ` Mais baixa: ${modelo.exemplo_pior.id}, nota ${modelo.exemplo_pior.nota}. ${modelo.exemplo_pior.motivo}`
                      : ''}
                  </span>
                </li>
              ))}
            </ul>
          </section>
        ) : null}

        <section className="bloco" aria-labelledby="sec-exp">
          <h2 id="sec-exp">Experimentos</h2>
          <p className="linha-ui">
            Recall e Hit desta seção são código do projeto. Fidelidade e correção factual ficam na origem RAGAS
            {e.ragas?.length ? ', com os números acima.' : ' e ainda não foram rodadas.'}
          </p>
          <p className={e.status === 'pendente' ? 'linha-ui pendente' : 'linha-ui'}>{e.status}</p>
          {rec ? (
            <>
              <p className="linha-ficha">
                Piloto {fmt(rec.n)} · {rec.indice}
              </p>
              <p className="linha-ficha">
                Baseline Recall@10 <span className="ficha-num">{fmt2(rec.baseline['recall@10'])}</span>
                {' '}Hit@10 <span className="ficha-num">{fmt2(rec.baseline['hit@10'])}</span>
                {' '}@20 <span className="ficha-num">{fmt2(rec.baseline['recall@20'])}</span>
                {' '}@30 <span className="ficha-num">{fmt2(rec.baseline['recall@30'])}</span>
              </p>
              <p className="linha-ficha">
                Expansão Recall@10 <span className="ficha-num">{fmt2(rec.expansao['recall@10'])}</span>
                {' '}Hit@10 <span className="ficha-num">{fmt2(rec.expansao['hit@10'])}</span>
                {' '}@20 <span className="ficha-num">{fmt2(rec.expansao['recall@20'])}</span>
                {' '}@30 <span className="ficha-num">{fmt2(rec.expansao['recall@30'])}</span>
              </p>
              {rec.rerank ? (
                <p className="linha-ficha">
                  Rerank top {rec.pool_rerank ?? 30} Recall@10{' '}
                  <span className="ficha-num">{fmt2(rec.rerank['recall@10'])}</span>
                  {' '}Hit@10 <span className="ficha-num">{fmt2(rec.rerank['hit@10'])}</span>
                  {' '}@20 <span className="ficha-num">{fmt2(rec.rerank['recall@20'])}</span>
                  {' '}@30 <span className="ficha-num">{fmt2(rec.rerank['recall@30'])}</span>
                </p>
              ) : null}
              {rec.producao ? (
                <p className="linha-ficha">
                  Produção {rec.producao.variante} k {rec.producao.k} Recall@10{' '}
                  <span className="ficha-num">{fmt2(rec.producao.metricas['recall@10'])}</span>
                  {' '}Hit@10 <span className="ficha-num">{fmt2(rec.producao.metricas['hit@10'])}</span>
                  {' '}@30 <span className="ficha-num">{fmt2(rec.producao.metricas['recall@30'])}</span>
                  {' '}Hit@30 <span className="ficha-num">{fmt2(rec.producao.metricas['hit@30'])}</span>
                </p>
              ) : null}
              {rec.producao?.multi_hop.map((item) => (
                <p key={`prod-${item.id}`} className="linha-ficha">
                  produção {item.id}
                  {item.gabarito.map((alvo) => (
                    <span key={alvo.chave}>
                      {' '}· {alvo.chave} {alvo.pos}
                    </span>
                  ))}
                </p>
              ))}
              {rec.multi_hop.map((item) => (
                <p key={item.id} className="linha-ficha">
                  {item.id}
                  {item.gabarito.map((alvo) => (
                    <span key={alvo.chave}>
                      {' '}· {alvo.chave} base {alvo.base} / exp {alvo.exp}
                      {alvo.rerank ? ` / rr ${alvo.rerank}` : ''}
                    </span>
                  ))}
                </p>
              ))}
            </>
          ) : (
            <p className="linha-ui">{e.estagio1}.</p>
          )}
          <p className="linha-ui">
            {e.estagio2}. {e.meta_golden}.
          </p>
        </section>

        <footer className="folha-rodape">
          <span>Snapshot</span>
          <span className="ficha-num">{dados.gerado_em}</span>
          <span>{rec ? 'Recall medido no piloto' : 'sem Recall@K inventado'}</span>
        </footer>
      </article>
    </div>
  )
}
