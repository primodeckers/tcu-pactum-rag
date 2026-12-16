"""Posição dos gabaritos multi-hop na lista rerankeada. Diagnóstico, não é a rota."""

from tcu_pactum.config import carregar
from tcu_pactum.corpus import ler_jsonl
from tcu_pactum.pipeline import carregar_buscador, filtros_da_consulta
from tcu_pactum.schema import ItemGolden

cfg = carregar("configs/exemplo_estagio1.yaml")
buscador = carregar_buscador(cfg)
itens = [i for i in ler_jsonl(cfg.golden, ItemGolden) if i.tipo == "multi_hop"]
for item in itens:
    filtros = filtros_da_consulta(cfg.recuperacao, item.pergunta)
    candidatos = buscador.buscar(item.pergunta, 50, filtros)
    print(f"ITEM {item.id} chunks={len(candidatos)}", flush=True)
    vistos = []
    for i, c in enumerate(candidatos, 1):
        chave = c.chunk.ref.chave
        if chave not in vistos:
            vistos.append(chave)
        for g in item.acordaos_suporte:
            if c.chunk.ref == g and chave == vistos[-1] and vistos.count(chave) == 1:
                print(
                    f"  {g.chave} chunk_pos={i} acordao_pos={len(vistos)} score={c.score:.3f}",
                    flush=True,
                )
    faltam = [g.chave for g in item.acordaos_suporte if g.chave not in vistos]
    if faltam:
        print(f"  fora_dos_50={faltam}", flush=True)
    print("  top8=" + ", ".join(vistos[:8]), flush=True)
