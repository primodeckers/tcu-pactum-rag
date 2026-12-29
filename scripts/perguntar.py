"""Responde uma pergunta com o índice do YAML e um gerador (Ollama ou API)."""

from __future__ import annotations

import argparse
import time
from pathlib import Path

from tcu_pactum.assistente.servico import Assistente
from tcu_pactum.config import ModeloConfig, carregar
from tcu_pactum.env import carregar_dotenv
from tcu_pactum.generation.cliente import criar
from tcu_pactum.pipeline import carregar_buscador

RAIZ = Path(__file__).parents[1]


def main() -> None:
    carregar_dotenv()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pergunta")
    parser.add_argument("--config", type=Path, default=RAIZ / "configs" / "exemplo_estagio1.yaml")
    parser.add_argument(
        "--provedor",
        default="ollama",
        choices=["ollama", "openai", "maritaca", "anthropic"],
    )
    parser.add_argument("--modelo", default="qwen3:14b")
    parser.add_argument(
        "--num-ctx",
        type=int,
        default=32768,
        help="só Ollama; 30 trechos somam ~23 mil tokens e o Ollama avalia só metade de num_ctx",
    )
    parser.add_argument("--k", type=int, help="trechos no prompt; padrão é o k do YAML")
    args = parser.parse_args()

    cfg = carregar(args.config)
    inicio = time.perf_counter()
    buscador = carregar_buscador(cfg, RAIZ)
    print(f"Índice carregado em {time.perf_counter() - inicio:.0f} s")

    gerador = criar(
        ModeloConfig(
            provedor=args.provedor,
            modelo=args.modelo,
            num_ctx=args.num_ctx if args.provedor == "ollama" else None,
        )
    )
    r = Assistente(cfg.recuperacao, buscador, gerador, args.k).responder(args.pergunta)

    print(f"\nBusca ({buscador.nome}) em {r.segundos_busca:.1f} s")
    print(f"Filtros: {r.filtros.model_dump(exclude_none=True)}")
    for i, t in enumerate(r.trechos, start=1):
        print(f"  [{i}] {t.score:7.3f}  {t.acordao}  {t.secao.value}  {t.regime.value}")
    print(f"\nResposta ({r.modelo}):\n{r.resposta}")
    print(
        f"\nTokens: entrada {r.tokens_entrada}, saída {r.tokens_saida}; "
        f"{r.segundos_geracao:.1f} s"
    )
    for c in r.citacoes:
        if not c.no_contexto:
            print(f"Citação fora do contexto recuperado: {c.acordao}")


if __name__ == "__main__":
    main()
