"""Gera os SVG de docs/assets. Edita o texto aqui e roda de novo; o SVG é saída."""

from __future__ import annotations

from html import escape
from pathlib import Path

DESTINO = Path(__file__).parents[1] / "docs" / "assets"
FONTE = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

AZUL_ESCURO = "#14254A"
AZUL = "#1D3870"
NO = "#1E3A6E"
BORDA = "#4A72B8"
BRANCO = "#FFFFFF"
SUAVE = "#B9C9E8"
AMARELO = "#F2C14E"
VERDE = "#4CC38A"
AMBAR = "#F2A93B"
CINZA = "#8A9BBF"
VERMELHO = "#E5675F"
ROXO = "#A78BFA"

STATUS = {"pronto": VERDE, "parcial": AMBAR, "afazer": CINZA, "juiz": ROXO}


def documento(largura: int, altura: int, titulo: str, subtitulo: str, corpo: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" \
width="{largura}" height="{altura}" role="img" aria-label="{escape(titulo)}">
  <defs>
    <linearGradient id="fundo" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{AZUL_ESCURO}"/>
      <stop offset="1" stop-color="{AZUL}"/>
    </linearGradient>
    <marker id="ponta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6"
      orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{AMARELO}"/></marker>
    <filter id="brilho" x="-100%" y="-100%" width="300%" height="300%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <style>
    text {{ font-family: {FONTE}; }}
    .fluxo {{ fill: none; stroke: {AMARELO}; stroke-width: 2.2; stroke-dasharray: 7 6;
      animation: correr 1s linear infinite; }}
    .fixo {{ fill: none; stroke: {AMARELO}; stroke-width: 2.2; }}
    @keyframes correr {{ to {{ stroke-dashoffset: -13; }} }}
    .surge {{ animation: surgir 7s ease-in-out infinite backwards; }}
    @keyframes surgir {{ 0% {{ opacity: 0; }} 6%, 88% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .fluxo, .surge {{ animation: none; opacity: 1; }}
    }}
  </style>
  <rect width="{largura}" height="{altura}" rx="18" fill="url(#fundo)"/>
  <text x="40" y="46" font-size="24" font-weight="700" fill="{BRANCO}">{escape(titulo)}</text>
  <text x="40" y="72" font-size="15" fill="{SUAVE}">{escape(subtitulo)}</text>
{corpo}
</svg>
"""


def no(
    x: float,
    y: float,
    w: float,
    h: float,
    titulo: str,
    linhas: tuple[str, ...] = (),
    status: str | None = None,
    borda: str = BORDA,
    fundo: str = NO,
    tamanho: int = 15,
) -> str:
    bloco = tamanho + (8 + 17 * len(linhas) if linhas else 0)
    base = y + (h - bloco) / 2 + tamanho * 0.82
    cx = x + w / 2
    partes = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fundo}" '
        f'stroke="{borda}" stroke-width="1.5"/>',
        f'  <text x="{cx}" y="{base:.1f}" text-anchor="middle" font-size="{tamanho}" '
        f'font-weight="700" fill="{BRANCO}">{escape(titulo)}</text>',
    ]
    for i, linha in enumerate(linhas):
        partes.append(
            f'  <text x="{cx}" y="{base + 22 + 17 * i:.1f}" text-anchor="middle" '
            f'font-size="12.5" fill="{SUAVE}">{escape(linha)}</text>'
        )
    if status:
        partes.append(
            f'  <circle cx="{x + w - 16}" cy="{y}" r="6" fill="{STATUS[status]}" '
            f'stroke="{AZUL_ESCURO}" stroke-width="2.5"/>'
        )
    return "\n".join(partes)


def seta(d: str, animada: bool = True) -> str:
    classe = "fluxo" if animada else "fixo"
    return f'  <path class="{classe}" d="{d}" marker-end="url(#ponta)"/>'


def pacote(caminho: str, dur: float, inicio: float = 0, cor: str = AMARELO, r: float = 5) -> str:
    return (
        f'  <circle r="{r}" fill="{cor}" filter="url(#brilho)">'
        f'<animateMotion dur="{dur}s" begin="{inicio}s" repeatCount="indefinite" '
        f'path="{caminho}"/></circle>'
    )


def faixa(x: float, y: float, w: float, h: float, rotulo: str) -> str:
    return (
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{BRANCO}" '
        f'fill-opacity="0.04" stroke="{BRANCO}" stroke-opacity="0.14"/>\n'
        f'  <text x="{x + 20}" y="{y + 24}" font-size="12" font-weight="700" '
        f'letter-spacing="1.6" fill="{AMARELO}">{escape(rotulo)}</text>'
    )


def rotulo(x: float, y: float, texto: str, cor: str = SUAVE, tamanho: float = 12.5,
           ancora: str = "start", peso: str = "400", estilo: str = "normal") -> str:
    return (
        f'  <text x="{x}" y="{y}" text-anchor="{ancora}" font-size="{tamanho}" '
        f'font-weight="{peso}" font-style="{estilo}" fill="{cor}">{escape(texto)}</text>'
    )


def legenda(x_final: float, y: float, itens: list[tuple[str, str]]) -> str:
    partes, x = [], x_final
    for status, texto in reversed(itens):
        largura = 7.2 * len(texto) + 26
        x -= largura
        partes.append(f'  <circle cx="{x + 6}" cy="{y - 4}" r="5" fill="{STATUS[status]}"/>')
        partes.append(rotulo(x + 16, y, texto, tamanho=12.5))
    return "\n".join(partes)


def pipeline() -> str:
    w, h = 190, 84
    c = []
    c.append(legenda(1160, 50, [("pronto", "código pronto"), ("parcial", "parcial"),
                                ("afazer", "a fazer")]))
    c.append(faixa(20, 92, 1160, 210, "INDEXAÇÃO · UMA VEZ, NA RTX 4090"))
    c.append(faixa(20, 318, 1160, 268, "CONSULTA · A CADA PERGUNTA"))

    c += [
        seta("M230 194H270"), seta("M460 194H500"), seta("M690 194H730"),
        seta("M920 194H935V182H960"), seta("M920 194H935V250H960"),
        seta("M1055 290V310H595V368"),
        seta("M230 410H270"), seta("M460 410H500"), seta("M690 410H730"), seta("M920 410H960"),
        seta("M1055 452V488"), seta("M960 520H920"), seta("M690 520H730"),
    ]
    c += [
        pacote("M135 194H935V182H1055", 6),
        pacote("M135 194H935V250H1055", 6, 3),
        pacote("M1055 290V310H595V410", 4, 1),
        pacote("M135 410H1055V520H825", 7),
        pacote("M135 410H1055V520H825", 7, 3.5),
        pacote("M595 520H825", 3, 0.5),
    ]
    c.append(rotulo(606, 346, "consulta os índices"))

    c += [
        no(40, 152, w, h, "Dados abertos do TCU", ("CSVs de acórdãos", "e de enunciados"),
           "afazer"),
        no(270, 152, w, h, "Ingestão", ("HTML → parágrafos", "marcação do regime legal"),
           "pronto"),
        no(500, 152, w, h, "Chunking", ("fixo, estrutural", "ou semântico"), "pronto"),
        no(730, 152, w, h, "Cabeçalho contextual", ("acórdão · data", "relator · seção"),
           "pronto"),
        f'  <rect x="950" y="124" width="210" height="166" rx="14" fill="none" '
        f'stroke="{AMARELO}" stroke-opacity="0.5" stroke-dasharray="4 4"/>',
        rotulo(1055, 144, "ÍNDICES", AMARELO, 11.5, "middle", "700"),
        no(960, 154, w, 56, "Qdrant", ("vetores densos",), "pronto"),
        no(960, 222, w, 56, "BM25", ("índice lexical",), "pronto"),
        no(40, 368, w, h, "Pergunta", ("em linguagem natural",), fundo="#2A4C8C"),
        no(270, 368, w, h, "Filtros", ("data · colegiado", "seção · regime"), "pronto"),
        no(500, 368, w, h, "Busca híbrida", ("BM25 + densa", "fusão RRF (k = 60)"), "pronto"),
        no(730, 368, w, h, "Reranking", ("cross-encoder", "50 candidatos → 8"), "pronto"),
        no(960, 368, w, h, "Geração (LLM)", ("citação obrigatória", "ou abstenção"),
           "parcial"),
        no(960, 488, w, 64, "Resposta", ("com acórdãos citados",), fundo="#2A4C8C"),
        no(730, 488, w, 64, "Avaliação", ("métricas + LLM-juiz",), "pronto"),
        no(500, 488, w, 64, "Golden Dataset", ("≥ 100 pares revisados",), "afazer"),
    ]
    return documento(1200, 606, "Pipeline do TCU-Pactum-RAG",
                     "A indexação roda uma vez; a consulta roda a cada pergunta", "\n".join(c))


def filtros() -> str:
    c = []
    c += [
        seta("M220 212H250V152H280"),
        seta("M490 152H520V212H550"), seta("M490 272H520V212H550"),
        seta("M720 212H780"),
        seta("M980 218H1005V162H1030"), seta("M980 218H1005V282H1030"),
        pacote("M125 212H250V152H520V212H880", 5),
        pacote("M385 272H520V212H880", 5, 2.5),
        pacote("M880 218H1005V162H1105", 4, 1),
        pacote("M880 218H1005V282H1105", 4, 3),
    ]
    c += [
        no(30, 170, 190, 84, "Pergunta", ("em linguagem natural",), fundo="#2A4C8C"),
        f'  <rect x="30" y="268" width="190" height="74" rx="10" fill="none" stroke="{SUAVE}" '
        f'stroke-opacity="0.5" stroke-dasharray="3 4"/>',
        rotulo(125, 291, "“O que o Plenário", BRANCO, 13, "middle", estilo="italic"),
        rotulo(125, 309, "decidiu sobre atestados", BRANCO, 13, "middle", estilo="italic"),
        rotulo(125, 327, "a partir de 2022?”", BRANCO, 13, "middle", estilo="italic"),
        no(280, 110, 210, 84, "Extração por regras",
           ("Plenário → colegiado", "a partir de 2022 → data"), "pronto"),
        no(280, 230, 210, 84, "Configuração (YAML)",
           ("filtros fixos do experimento", "seção ∈ {Voto, Acórdão}"), "pronto"),
        no(550, 170, 170, 84, "Combinar", ("a pergunta prevalece", "sobre a configuração"),
           "pronto"),
        f'  <rect x="780" y="120" width="200" height="196" rx="12" fill="{NO}" '
        f'stroke="{AMARELO}" stroke-width="1.5"/>',
        rotulo(880, 146, "Filtros resultantes", BRANCO, 15, "middle", "700"),
    ]
    chips = [
        ("colegiado = Plenário", VERDE),
        ("data ≥ 01/01/2022", VERDE),
        ("seção ∈ {Voto, Acórdão}", VERDE),
        ("regime: sem filtro", CINZA),
    ]
    for i, (texto, cor) in enumerate(chips):
        y = 160 + 38 * i
        c.append(
            f'  <rect x="792" y="{y}" width="176" height="30" rx="15" fill="{cor}" '
            f'fill-opacity="0.16" stroke="{cor}"/>'
        )
        c.append(rotulo(880, y + 20, texto, BRANCO, 12.5, "middle"))
    c += [
        no(1030, 120, 150, 84, "BM25", ("pontua só os", "chunks aceitos"), "pronto"),
        no(1030, 240, 150, 84, "Qdrant", ("filtro dentro da", "busca vetorial"), "pronto"),
    ]

    c.append(rotulo(40, 384, "POR QUE FILTRAR ANTES DO RANQUEAMENTO", AMARELO, 12, peso="700"))
    paineis = [
        (30, "Filtrar antes · como o projeto faz", VERDE, [True] * 8,
         "o top-8 vem completo, só com trechos que passam no filtro"),
        (615, "Filtrar depois · sobre o top-K já ranqueado", VERMELHO,
         [True, False, False, True, False, False, True, False],
         "5 dos 8 trechos são descartados: sobram só 3"),
    ]
    for x, titulo, cor, slots, legenda_painel in paineis:
        c.append(
            f'  <rect x="{x}" y="400" width="555" height="176" rx="14" fill="{BRANCO}" '
            f'fill-opacity="0.04" stroke="{cor}" stroke-opacity="0.6"/>'
        )
        c.append(rotulo(x + 24, 432, titulo, cor, 15, peso="700"))
        x0 = x + 36
        for i, aceito in enumerate(slots):
            sx = x0 + i * 62
            atraso = f"{0.25 * i:.2f}s"
            cor_slot = VERDE if aceito else VERMELHO
            marca = (
                f'<path d="M{sx + 15} {475}l7 8l13 -16" fill="none" stroke="{BRANCO}" '
                f'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
                if aceito else
                f'<path d="M{sx + 16} {463}l16 16M{sx + 32} {463}l-16 16" stroke="{BRANCO}" '
                f'stroke-width="3" stroke-linecap="round"/>'
            )
            c.append(
                f'  <g class="surge" style="animation-delay:{atraso}">'
                f'<rect x="{sx}" y="448" width="48" height="48" rx="9" fill="{cor_slot}" '
                f'fill-opacity="{0.85 if aceito else 0.55}"/>{marca}</g>'
            )
            c.append(rotulo(sx + 24, 516, f"#{i + 1}", SUAVE, 11.5, "middle"))
        c.append(rotulo(x + 24, 552, legenda_painel, BRANCO, 13.5))
    return documento(1200, 600, "Filtros por metadados",
                     "Uma camada que vale para qualquer variante de busca, aplicada antes do "
                     "ranqueamento", "\n".join(c))


def estagios() -> str:
    c = []
    c += [
        seta("M200 255H240"), seta("M690 255H730"), seta("M880 255H920"),
        seta("M1050 410V440"),
        pacote("M115 255H1050V470", 7),
        pacote("M115 255H1050V470", 7, 3.5),
    ]
    c.append(no(30, 205, 170, 100, "Teste-piloto", ("≈ 20 perguntas", "mede tempos na GPU"),
                "afazer"))

    c.append(
        f'  <rect x="240" y="100" width="450" height="310" rx="14" fill="{NO}" '
        f'stroke="{AMARELO}" stroke-width="1.5"/>'
    )
    c.append(rotulo(260, 128, "ESTÁGIO 1 · RECUPERAÇÃO", AMARELO, 12.5, peso="700"))
    colunas = [
        ("Chunking", ["fixo", "estrutural", "semântico"], 1.5),
        ("Embedding", ["BGE-M3", "E5-large", "Qwen3-Emb."], 4.5),
        ("Busca", ["densa", "híbrida", "+ rerank"], 13.5),
    ]
    for i, (titulo, opcoes, dur) in enumerate(colunas):
        x = 260 + 145 * i
        c.append(rotulo(x + 65, 160, titulo, BRANCO, 14, "middle", "700"))
        for j, opcao in enumerate(opcoes):
            y = 172 + 42 * j
            c.append(
                f'  <rect x="{x}" y="{y}" width="130" height="34" rx="8" fill="{BRANCO}" '
                f'fill-opacity="0.07" stroke="{BORDA}"/>'
            )
            c.append(rotulo(x + 65, y + 22, opcao, BRANCO, 13, "middle"))
        c.append(
            f'  <rect x="{x - 3}" y="169" width="136" height="40" rx="10" fill="none" '
            f'stroke="{AMARELO}" stroke-width="2.5">'
            f'<animate attributeName="y" values="169;211;253" calcMode="discrete" '
            f'dur="{dur}s" repeatCount="indefinite"/></rect>'
        )
        if i:
            c.append(rotulo(x - 7.5, 236, "×", AMARELO, 20, "middle", "700"))
    c.append(rotulo(465, 324, "× filtros por metadados: com e sem", SUAVE, 13, "middle"))
    c.append(
        f'  <rect x="256" y="350" width="418" height="44" rx="10" fill="{VERDE}" '
        f'fill-opacity="0.15" stroke="{VERDE}"/>'
    )
    c.append(rotulo(465, 377, "mede Recall@K, Hit@K e MRR, sem gerar respostas", BRANCO, 13.5,
                    "middle", "700"))

    c.append(no(730, 205, 150, 100, "Seleção", ("1 ou 2 melhores", "configurações"),
                borda=AMARELO))

    c.append(
        f'  <rect x="920" y="100" width="260" height="310" rx="14" fill="{NO}" '
        f'stroke="{AMARELO}" stroke-width="1.5"/>'
    )
    c.append(rotulo(940, 128, "ESTÁGIO 2 · GERAÇÃO", AMARELO, 12.5, peso="700"))
    grupos = [
        ("Abertos · Ollama na 4090", ["Llama · Qwen · Gemma", "7B–14B e 27B–32B"], 158),
        ("Proprietários · API", ["GPT · Claude · Gemini", "Sabiá"], 262),
    ]
    for titulo, chips, y in grupos:
        c.append(rotulo(940, y, titulo, BRANCO, 13.5, peso="700"))
        for j, chip in enumerate(chips):
            cy = y + 10 + 38 * j
            c.append(
                f'  <rect x="940" y="{cy}" width="220" height="30" rx="8" fill="{ROXO}" '
                f'fill-opacity="0.16" stroke="{ROXO}"/>'
            )
            c.append(rotulo(1050, cy + 20, chip, BRANCO, 13, "middle"))
    c.append(
        f'  <rect x="936" y="350" width="228" height="44" rx="10" fill="{VERDE}" '
        f'fill-opacity="0.15" stroke="{VERDE}"/>'
    )
    c.append(rotulo(1050, 368, "fidelidade · correção · citação", BRANCO, 12.5, "middle", "700"))
    c.append(rotulo(1050, 385, "alucinação · latência · custo", BRANCO, 12.5, "middle", "700"))

    c.append(no(920, 440, 260, 64, "Análise por tipo de pergunta",
                ("e taxonomia de alucinações",), "afazer"))
    return documento(1200, 530, "Experimentos em dois estágios",
                     "Primeiro a recuperação, depois a geração: a matriz completa não caberia "
                     "no prazo", "\n".join(c))


def avaliacao() -> str:
    c = []
    c.append(legenda(1160, 50, [("pronto", "calculado em código"), ("juiz", "usa LLM-juiz")]))
    c += [
        seta("M210 338H260"),
        seta("M330 286V128H470"),
        seta("M400 338H440V242H470"), seta("M400 338H470"), seta("M400 338H440V434H470"),
        seta("M760 242H795V338H830"), seta("M760 338H830"), seta("M760 434H795V338H830"),
        seta("M1000 338H1030"),
        pacote("M120 338H330V128H615", 6),
        pacote("M120 338H440V242H795V338H915", 6, 1.5),
        pacote("M120 338H1105", 6, 3),
        pacote("M120 338H440V434H795V338H915", 6, 4.5),
    ]
    c.append(no(30, 296, 180, 84, "Resposta gerada", ("com os trechos", "recuperados"),
                fundo="#2A4C8C"))
    c.append(
        f'  <path d="M260 338L330 286L400 338L330 390z" fill="{NO}" stroke="{AMARELO}" '
        f'stroke-width="1.5"/>'
    )
    c.append(rotulo(330, 343, "Abstenção?", BRANCO, 14, "middle", "700"))
    c.append(rotulo(340, 272, "sim", AMARELO, 13, peso="700"))
    c.append(rotulo(408, 328, "não", AMARELO, 13, peso="700"))
    c += [
        no(470, 86, 290, 84, "Taxa de abstenção",
           ("correta: nas perguntas fora de escopo", "indevida: nas demais"), "pronto"),
        no(470, 200, 290, 84, "Exatidão da citação",
           ("precisão e revocação contra o gabarito", "inventadas · fora do contexto · ambíguas"),
           "pronto"),
        no(470, 296, 290, 84, "Faithfulness · RAGAS",
           ("afirmações sustentadas", "pelo contexto recuperado"), "juiz"),
        no(470, 392, 290, 84, "FactualCorrectness · RAGAS",
           ("afirmações comparadas com", "a resposta de referência"), "juiz"),
        no(830, 296, 170, 84, "Alucinação", ("taxa por afirmação", "e por resposta"), "pronto"),
        no(1030, 296, 150, 84, "Conferência", ("amostra manual", "falsa confirmação"),
           "afazer"),
    ]
    c.append(rotulo(40, 518, "Respostas de abstenção não recebem nota de fidelidade: quase não "
                    "têm afirmações, e a nota perderia o sentido.", SUAVE, 13))
    return documento(1200, 540, "Como cada resposta é avaliada",
                     "Métricas em código onde dá; LLM-juiz só onde é preciso interpretar o texto",
                     "\n".join(c))


def cronograma() -> str:
    x0, px = 330, 17
    linhas = [
        ("Fase 1 · coleta, recorte e limpeza", 0, 7, AMARELO),
        ("Golden v1 · chunking e indexação", 8, 14, AMARELO),
        ("Pipeline completo · piloto · estágio 1", 15, 21, AMARELO),
        ("Estágio 2 parcial · assistente · slides", 22, 26, AMARELO),
        ("Estágio 2 completo · revisão · erros", 28, 42, "#7FA3E0"),
        ("Relatório · limpeza · publicação", 43, 46, "#7FA3E0"),
    ]
    semanas = ["22/11", "29/11", "06/12", "13/12", "20/12", "27/12", "03/01"]
    c = []
    for i, data in enumerate(semanas):
        x = x0 + 7 * i * px
        c.append(f'  <line x1="{x}" y1="112" x2="{x}" y2="360" stroke="{BRANCO}" '
                 f'stroke-opacity="0.12"/>')
        c.append(rotulo(x + 4, 106, data, SUAVE, 12))
    for i, (texto, ini, fim, cor) in enumerate(linhas):
        y = 140 + 40 * i
        largura = (fim - ini + 1) * px
        c.append(rotulo(40, y + 5, texto, "#DCE6F7", 14))
        c.append(
            f'  <rect x="{x0 + ini * px}" y="{y - 11}" width="{largura}" height="22" rx="6" '
            f'fill="{cor}"><animate attributeName="width" values="0;{largura}" dur="0.9s" '
            f'begin="{0.25 * i:.2f}s" fill="freeze" calcMode="spline" keyTimes="0;1" '
            f'keySplines="0.2 0.8 0.2 1"/></rect>'
        )
    marcos = [(27, "19/12 · Apresentação"), (47, "08/01 · Relatório e GitHub")]
    for dia, texto in marcos:
        x = x0 + dia * px + px / 2
        c.append(f'  <line x1="{x}" y1="112" x2="{x}" y2="362" stroke="{VERMELHO}" '
                 f'stroke-width="2" stroke-dasharray="5 5"/>')
        c.append(
            f'  <circle cx="{x}" cy="378" r="8" fill="none" stroke="{VERMELHO}" stroke-width="2">'
            f'<animate attributeName="r" values="8;18" dur="1.8s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.9;0" dur="1.8s" '
            f'repeatCount="indefinite"/></circle>'
        )
        c.append(f'  <path d="M{x} 368l10 10l-10 10l-10 -10z" fill="{VERMELHO}"/>')
        c.append(rotulo(x - 18, 383, texto, BRANCO, 14, "end", "700"))
    return documento(1200, 410, "Calendário sugerido",
                     "De 22/11/2026 a 08/01/2027 · ajustar com o grupo", "\n".join(c))


def golden() -> str:
    partes = [
        ("Busca direta", 35, BORDA, "um único acórdão"),
        ("Multi-hop", 25, ROXO, "dois ou mais acórdãos"),
        ("Evolução", 20, AMARELO, "8.666 → 14.133"),
        ("Fora de escopo", 20, VERMELHO, "abstenção e premissa falsa"),
    ]
    c, x = [], 40.0
    total = 1120
    for i, (nome, pct, cor, desc) in enumerate(partes):
        w = total * pct / 100
        escuro = cor in (AMARELO,)
        c.append(
            f'  <rect x="{x}" y="100" width="{w - 4}" height="52" rx="8" fill="{cor}">'
            f'<animate attributeName="width" values="0;{w - 4}" dur="0.8s" '
            f'begin="{0.3 * i:.1f}s" fill="freeze"/></rect>'
        )
        cor_texto = AZUL_ESCURO if escuro else BRANCO
        espera = (0.3 * i + 0.5) / 1.5
        c.append(
            "  <g>"
            + rotulo(x + 16, 132, f"{nome} · {pct}%", cor_texto, 15, peso="700").strip()
            + f'<animate attributeName="opacity" values="0;0;1" keyTimes="0;{espera:.2f};1" '
            f'dur="1.5s" fill="freeze"/></g>'
        )
        c.append(rotulo(x + 16, 178, desc, SUAVE, 13))
        x += w
    return documento(1200, 200, "Composição do Golden Dataset",
                     "Mínimo de 100 pares revisados pela equipe; meta de até 250", "\n".join(c))


def infra() -> str:
    c = []
    cartoes = [
        (40, "RTX 4090 · 24 GB", "estação do Renê", VERDE,
         [("Embeddings", "BGE-M3 · E5 · Qwen3"), ("Reranking", "bge-reranker-v2-m3"),
          ("LLMs abertos", "Llama · Qwen · Gemma, via Ollama")]),
        (630, "APIs", "qualquer integrante", ROXO,
         [("LLMs proprietários", "GPT · Claude · Gemini"), ("Sabiá", "Maritaca"),
          ("LLM-juiz", "modelo maior, diferente dos avaliados")]),
    ]
    for x, titulo, sub, cor, itens in cartoes:
        c.append(
            f'  <rect x="{x}" y="110" width="530" height="300" rx="16" fill="{NO}" '
            f'stroke="{cor}" stroke-width="1.5"/>'
        )
        c.append(rotulo(x + 28, 150, titulo, BRANCO, 22, peso="700"))
        c.append(rotulo(x + 28, 176, sub, cor, 14, peso="700"))
        for i, (nome, detalhe) in enumerate(itens):
            y = 200 + 62 * i
            c.append(
                f'  <rect x="{x + 24}" y="{y}" width="482" height="50" rx="10" fill="{BRANCO}" '
                f'fill-opacity="0.05"/>'
            )
            c.append(rotulo(x + 44, y + 21, nome, BRANCO, 15, peso="700"))
            c.append(rotulo(x + 44, y + 40, detalhe, SUAVE, 13))
    c.append(rotulo(600, 450, "resultados e configuração de cada rodada voltam ao repositório",
                    SUAVE, 14, "middle"))
    return documento(
        1200, 480, "Onde cada coisa roda",
        "A GPU é um recurso só; as APIs estão disponíveis para toda a equipe", "\n".join(c),
    )


def main() -> None:
    DESTINO.mkdir(parents=True, exist_ok=True)
    for nome, gerar in {
        "pipeline": pipeline,
        "filtros": filtros,
        "estagios": estagios,
        "avaliacao": avaliacao,
        "cronograma": cronograma,
        "golden": golden,
        "infra": infra,
    }.items():
        (DESTINO / f"{nome}.svg").write_text(gerar(), encoding="utf-8")
        print(f"docs/assets/{nome}.svg")


if __name__ == "__main__":
    main()
