import pytest

from tcu_pactum.config import RecuperacaoConfig
from tcu_pactum.pipeline import filtros_da_consulta, montar_buscador
from tcu_pactum.retrieval.densa import indexar_em_memoria
from tcu_pactum.schema import Regime, Secao


class RerankerInvertido:
    def pontuar(self, consulta, textos):
        return [-float(i) for i in range(len(textos))][::-1]


def test_variantes(chunks, embedder):
    densa = indexar_em_memoria(chunks, embedder)
    cliente, colecao = densa.cliente, densa.colecao
    pergunta = "prorrogação de contrato de serviço contínuo"

    bm25 = montar_buscador(RecuperacaoConfig(variante="bm25"), chunks)
    assert bm25.nome == "bm25"

    hibrida = montar_buscador(
        RecuperacaoConfig(variante="hibrida", k_candidatos=5), chunks, cliente, colecao, embedder
    )
    assert hibrida.buscar(pergunta, k=1)[0].chunk.ref.numero == 89

    rerank = montar_buscador(
        RecuperacaoConfig(k_candidatos=5), chunks, cliente, colecao, embedder, RerankerInvertido()
    )
    assert rerank.nome.endswith("+rerank")
    assert len(rerank.buscar(pergunta, k=2)) == 2


def test_variante_densa_sem_qdrant_falha(chunks):
    with pytest.raises(ValueError, match="Qdrant"):
        montar_buscador(RecuperacaoConfig(variante="densa"), chunks)


def test_filtros_da_consulta():
    cfg = RecuperacaoConfig(
        filtros={"fixos": {"secoes": ["Voto", "Acórdão"]}, "extrair_da_pergunta": True}
    )
    filtros = filtros_da_consulta(cfg, "O que diz a Lei 14.133 sobre reajuste?")
    assert filtros.secoes == {Secao.VOTO, Secao.ACORDAO}
    assert filtros.regimes == {Regime.LEI_14133, Regime.AMBOS}

    cfg.filtros.extrair_da_pergunta = False
    assert filtros_da_consulta(cfg, "Lei 14.133").regimes is None
