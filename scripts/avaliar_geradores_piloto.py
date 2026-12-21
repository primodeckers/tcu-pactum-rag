"""Respostas dos 10 pares assinados, com a busca de produção.

Busca: configs/exemplo_estagio1.yaml (k=30, um passe do BGE, sem expansão).
Geradores: Qwen na GPU; Sabiá e GPT na API, ao mesmo tempo.
Não chama o Opus. O cliente grava custo 0; o arquivo guarda os tokens.

Uso, na raiz, em dois passos (o primeiro segura o Qdrant e a GPU):
  .venv/Scripts/python.exe scripts/avaliar_geradores_piloto.py recuperar
  .venv/Scripts/python.exe scripts/avaliar_geradores_piloto.py gerar

No golden_v0, filtrado por nível, com os quatro geradores de contexto completo
(Qwen 3 e Gemma 3 na GPU, um depois do outro; Sabiá e GPT na API, ao mesmo tempo).
Arquivos separados do piloto, com sufixo golden_v0_<nivel>:
  .venv/Scripts/python.exe scripts/avaliar_geradores_piloto.py golden ouro recuperar
  .venv/Scripts/python.exe scripts/avaliar_geradores_piloto.py golden ouro gerar
"""

from __future__ import annotations

import json
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tcu_pactum.config import ModeloConfig, carregar
from tcu_pactum.corpus import ler_jsonl
from tcu_pactum.env import carregar_dotenv
from tcu_pactum.evaluation.abstencao import eh_abstencao, taxas
from tcu_pactum.evaluation.citacao import avaliar_citacoes
from tcu_pactum.generation.cliente import criar
from tcu_pactum.generation.prompts import montar_mensagens
from tcu_pactum.pipeline import carregar_buscador, filtros_da_consulta
from tcu_pactum.schema import Candidato, ItemGolden, RefAcordao, TipoPergunta

RAIZ = Path(__file__).resolve().parents[1]
CONFIG_BUSCA = RAIZ / "configs" / "exemplo_estagio1.yaml"
CONTEXTOS = RAIZ / "data" / "avaliacao" / "contextos_piloto_k30.jsonl"
CONTEXTOS_GEMMA = RAIZ / "data" / "avaliacao" / "contextos_gemma_k30.jsonl"
SAIDA = RAIZ / "data" / "avaliacao" / "geradores_piloto_k30.jsonl"
GOLDEN_V0 = RAIZ / "data" / "golden" / "golden_v0.jsonl"
NIVEL: str | None = None

GERADORES = (
    # 32768: o prompt com 30 chunks tem ~23 mil tokens. O Ollama avalia só metade de
    # num_ctx (16384 → 8.194 tokens medidos em 20/12), então o piloto original do Qwen
    # viu cerca de um terço do contexto.
    ModeloConfig(provedor="ollama", modelo="qwen3:14b", num_ctx=32768),
    ModeloConfig(provedor="maritaca", modelo="sabia-4"),
    ModeloConfig(provedor="openai", modelo="gpt-5.2"),
)
GEMMA = ModeloConfig(provedor="ollama", modelo="gemma2:9b", num_ctx=8192)
GEMMA3 = ModeloConfig(provedor="ollama", modelo="gemma3:12b", num_ctx=32768)


def usar_golden(nivel: str) -> None:
    """Aponta a rodada para o golden_v0 filtrado por nível, em arquivos próprios."""
    global NIVEL, CONTEXTOS, SAIDA
    NIVEL = nivel
    CONTEXTOS = RAIZ / "data" / "avaliacao" / f"contextos_golden_v0_{nivel}_k30.jsonl"
    SAIDA = RAIZ / "data" / "avaliacao" / f"geradores_golden_v0_{nivel}_k30.jsonl"


def recuperar(destino: Path | None = None) -> None:
    destino = destino or CONTEXTOS
    cfg = carregar(CONFIG_BUSCA)
    if NIVEL:
        itens = [x for x in ler_jsonl(GOLDEN_V0, ItemGolden) if x.nivel == NIVEL]
    else:
        itens = list(ler_jsonl(cfg.golden, ItemGolden))
    print(f"busca k={cfg.recuperacao.k} itens={len(itens)}", flush=True)
    buscador = carregar_buscador(cfg)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("w", encoding="utf-8") as saida:
        for i, item in enumerate(itens, start=1):
            filtros = filtros_da_consulta(cfg.recuperacao, item.pergunta)
            candidatos = buscador.buscar(item.pergunta, cfg.recuperacao.k, filtros)
            saida.write(
                json.dumps(
                    {
                        "id": item.id,
                        "tipo": item.tipo.value,
                        "pergunta": item.pergunta,
                        "acordaos_suporte": [r.model_dump(mode="json") for r in item.acordaos_suporte],
                        "candidatos": [c.model_dump(mode="json") for c in candidatos],
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )
            saida.flush()
            print(f"[{i}/{len(itens)}] {item.id} chunks={len(candidatos)}", flush=True)
    cliente = buscador.base.buscadores[1].cliente
    cliente.close()
    print(f"arquivo={destino}", flush=True)


def ja_feitos() -> set[tuple[str, str]]:
    if not SAIDA.exists():
        return set()
    feitos = set()
    for linha in SAIDA.read_text(encoding="utf-8").splitlines():
        if not linha.strip():
            continue
        registro = json.loads(linha)
        if registro.get("erro"):
            continue
        feitos.add((registro["id"], registro["modelo"]))
    return feitos


def avaliar_um(item: dict, modelo: ModeloConfig, feitos: set[tuple[str, str]]) -> dict | None:
    if (item["id"], modelo.modelo) in feitos:
        print(f"pula {item['id']} {modelo.modelo}", flush=True)
        return None
    candidatos = [Candidato.model_validate(c) for c in item["candidatos"]]
    gabarito = [RefAcordao.model_validate(r) for r in item["acordaos_suporte"]]
    gerador = criar(modelo)
    try:
        gerada = gerador.gerar(montar_mensagens(item["pergunta"], candidatos))
        citacao = avaliar_citacoes(
            gerada.texto,
            gabarito,
            [c.chunk.ref for c in candidatos],
        )
        registro = {
            "id": item["id"],
            "tipo": item["tipo"],
            "provedor": modelo.provedor,
            "modelo": modelo.modelo,
            "texto": gerada.texto,
            "abstencao": eh_abstencao(gerada.texto),
            "precisao_citacao": citacao.precisao,
            "revocacao_citacao": citacao.revocacao,
            "ambiguas": citacao.ambiguas,
            "fora_do_contexto": citacao.fora_do_contexto,
            "tokens_entrada": gerada.tokens_entrada,
            "tokens_saida": gerada.tokens_saida,
            "latencia_s": round(gerada.latencia_s, 3),
            "custo_usd": gerada.custo_usd,
        }
    except Exception as erro:
        registro = {
            "id": item["id"],
            "tipo": item["tipo"],
            "provedor": modelo.provedor,
            "modelo": modelo.modelo,
            "texto": "",
            "abstencao": None,
            "precisao_citacao": None,
            "revocacao_citacao": None,
            "ambiguas": None,
            "fora_do_contexto": None,
            "tokens_entrada": 0,
            "tokens_saida": 0,
            "latencia_s": None,
            "custo_usd": 0.0,
            "erro": str(erro)[:300],
        }
        print(f"{item['id']} {modelo.modelo} erro {erro}", flush=True)
        return registro
    print(
        f"{item['id']} {modelo.modelo} abst={registro['abstencao']} "
        f"prec={registro['precisao_citacao']} rev={registro['revocacao_citacao']} "
        f"lat={registro['latencia_s']}",
        flush=True,
    )
    return registro


def _media(valores: list[float]) -> float | None:
    return round(sum(valores) / len(valores), 3) if valores else None


def resumir(linhas: list[dict]) -> None:
    por_modelo: dict[str, list[dict]] = {}
    for linha in linhas:
        if linha.get("erro"):
            continue
        por_modelo.setdefault(linha["modelo"], []).append(linha)
    for modelo, grupo in por_modelo.items():
        respostas = [g["texto"] for g in grupo]
        tipos = [TipoPergunta(g["tipo"]) for g in grupo]
        precisao = [g["precisao_citacao"] for g in grupo if g["precisao_citacao"] is not None]
        revocacao = [g["revocacao_citacao"] for g in grupo if g["revocacao_citacao"] is not None]
        latencias = [g["latencia_s"] for g in grupo if g["latencia_s"] is not None]
        print(
            f"{modelo} n={len(grupo)} "
            f"precisao={_media(precisao)} revocacao={_media(revocacao)} "
            f"latencia_s={_media(latencias)} "
            f"tokens_in={sum(g['tokens_entrada'] for g in grupo)} "
            f"tokens_out={sum(g['tokens_saida'] for g in grupo)} "
            f"custo_cliente_usd={sum(g['custo_usd'] for g in grupo)} "
            f"taxas={taxas(respostas, tipos)}",
            flush=True,
        )


def gerar() -> None:
    carregar_dotenv()
    if not CONTEXTOS.exists():
        raise SystemExit("falta a busca; rode antes com o argumento recuperar")
    itens = [json.loads(l) for l in CONTEXTOS.read_text(encoding="utf-8").splitlines() if l.strip()]
    feitos = ja_feitos()
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    qwen = GERADORES[0]
    apis = GERADORES[1:]
    prontos = frozenset(feitos)

    trava = threading.Lock()

    def gravar(registro: dict) -> None:
        with trava:
            with SAIDA.open("a", encoding="utf-8") as saida:
                saida.write(json.dumps(registro, ensure_ascii=False) + "\n")

    def serie(modelo: ModeloConfig) -> None:
        for item in itens:
            registro = avaliar_um(item, modelo, prontos)
            if registro is not None:
                gravar(registro)

    with ThreadPoolExecutor(max_workers=2) as pool:
        futuros = [pool.submit(serie, modelo) for modelo in apis]
        serie(qwen)
        for futuro in futuros:
            futuro.result()
    linhas = [json.loads(l) for l in SAIDA.read_text(encoding="utf-8").splitlines() if l.strip()]
    resumir(linhas)


def gerar_modelo(modelo: ModeloConfig, contextos: Path = CONTEXTOS) -> None:
    carregar_dotenv()
    if not contextos.exists():
        raise SystemExit("falta a busca; rode antes com o argumento recuperar")
    itens = [json.loads(l) for l in contextos.read_text(encoding="utf-8").splitlines() if l.strip()]
    prontos = frozenset(ja_feitos())
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    print(f"modelo={modelo.modelo} num_ctx={modelo.num_ctx} pares={len(itens)}", flush=True)
    with SAIDA.open("a", encoding="utf-8") as saida:
        for item in itens:
            registro = avaliar_um(item, modelo, prontos)
            if registro is None:
                continue
            saida.write(json.dumps(registro, ensure_ascii=False) + "\n")
            saida.flush()
    linhas = [json.loads(l) for l in SAIDA.read_text(encoding="utf-8").splitlines() if l.strip()]
    resumir([l for l in linhas if l.get("modelo") == modelo.modelo])


def gerar_golden() -> None:
    """Sabiá e GPT em paralelo na API; Qwen e depois Gemma 3 na GPU."""
    carregar_dotenv()
    if not CONTEXTOS.exists():
        raise SystemExit("falta a busca; rode antes com golden <nivel> recuperar")
    itens = [
        json.loads(linha)
        for linha in CONTEXTOS.read_text(encoding="utf-8").splitlines()
        if linha.strip()
    ]
    prontos = frozenset(ja_feitos())
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    trava = threading.Lock()
    print(f"golden_v0 nivel={NIVEL} pares={len(itens)} feitos={len(prontos)}", flush=True)

    def serie(modelo: ModeloConfig) -> None:
        for item in itens:
            registro = avaliar_um(item, modelo, prontos)
            if registro is None:
                continue
            with trava, SAIDA.open("a", encoding="utf-8") as saida:
                saida.write(json.dumps(registro, ensure_ascii=False) + "\n")

    with ThreadPoolExecutor(max_workers=2) as pool:
        futuros = [pool.submit(serie, modelo) for modelo in GERADORES[1:]]
        serie(GERADORES[0])
        serie(GEMMA3)
        for futuro in futuros:
            futuro.result()
    linhas = [
        json.loads(linha)
        for linha in SAIDA.read_text(encoding="utf-8").splitlines()
        if linha.strip()
    ]
    resumir(linhas)


def refazer(modelo: ModeloConfig) -> None:
    """Descarta as linhas do modelo e gera de novo com os mesmos 30 chunks dos demais."""
    if SAIDA.exists():
        linhas = [
            json.loads(linha)
            for linha in SAIDA.read_text(encoding="utf-8").splitlines()
            if linha.strip() and json.loads(linha).get("modelo") != modelo.modelo
        ]
        SAIDA.write_text(
            "".join(json.dumps(registro, ensure_ascii=False) + "\n" for registro in linhas),
            encoding="utf-8",
        )
        print(f"mantidos={len(linhas)} sem {modelo.modelo}", flush=True)
    gerar_modelo(modelo, CONTEXTOS)


def main() -> None:
    if len(sys.argv) == 4 and sys.argv[1] == "golden" and sys.argv[2] in {"ouro", "prata"}:
        usar_golden(sys.argv[2])
        if sys.argv[3] == "recuperar":
            recuperar()
        elif sys.argv[3] == "gerar":
            gerar_golden()
        else:
            raise SystemExit("uso: avaliar_geradores_piloto.py golden ouro|prata recuperar|gerar")
        return
    if len(sys.argv) != 2 or sys.argv[1] not in {"recuperar", "gerar", "gemma", "qwen", "gemma3"}:
        raise SystemExit("uso: avaliar_geradores_piloto.py recuperar|gerar|gemma|qwen|gemma3")
    if sys.argv[1] == "qwen":
        refazer(GERADORES[0])
    elif sys.argv[1] == "gemma3":
        refazer(GEMMA3)
    elif sys.argv[1] == "recuperar":
        recuperar()
    elif sys.argv[1] == "gemma":
        recuperar(CONTEXTOS_GEMMA)
        if SAIDA.exists():
            linhas = [
                json.loads(l)
                for l in SAIDA.read_text(encoding="utf-8").splitlines()
                if l.strip() and json.loads(l).get("modelo") != GEMMA.modelo
            ]
            SAIDA.write_text(
                "".join(json.dumps(l, ensure_ascii=False) + "\n" for l in linhas),
                encoding="utf-8",
            )
            print(f"mantidos={len(linhas)} sem {GEMMA.modelo}", flush=True)
        gerar_modelo(
            ModeloConfig(provedor="ollama", modelo="gemma2:9b", num_ctx=32768),
            CONTEXTOS_GEMMA,
        )
    else:
        gerar()


if __name__ == "__main__":
    main()
