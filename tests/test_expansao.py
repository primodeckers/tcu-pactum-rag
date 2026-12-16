from tcu_pactum.retrieval.expansao import expandir
from tcu_pactum.retrieval.hibrida import reranquear
from tcu_pactum.schema import Candidato


class _Invertido:
    def pontuar(self, consulta: str, textos: list[str]) -> list[float]:
        return [float(i) for i in range(len(textos))]


def test_pergunta_simples_nao_se_parte():
    pergunta = "É lícito exigir atestados acima de 50% do quantitativo?"
    assert expandir(pergunta) == [pergunta]


def test_pergunta_coordenada_gera_as_partes():
    pergunta = (
        "Como deve ser comprovada a prestação de serviços em um atestado, "
        "e quais requisitos legais devem ser observados?"
    )
    variantes = expandir(pergunta)
    assert variantes[0] == pergunta
    assert len(variantes) == 3
    assert variantes[1].startswith("Como deve ser comprovada")
    assert variantes[2].startswith("quais requisitos")


def test_rerank_poe_o_ultimo_do_pool_na_frente(chunks):
    candidatos = [Candidato(chunk=c, score=1.0) for c in chunks[:3]]
    saida = reranquear(_Invertido(), "pergunta original", candidatos, k=2, pool=3)
    assert [c.chunk.id for c in saida] == [candidatos[2].chunk.id, candidatos[1].chunk.id]
