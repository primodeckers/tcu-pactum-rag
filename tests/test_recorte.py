from datetime import date

from tcu_pactum.corpus import gravar_jsonl, ler_jsonl
from tcu_pactum.ingest.recorte import no_recorte
from tcu_pactum.schema import Acordao, Colegiado, RefAcordao, Regime, Secao


def _acordao(assunto: str = "", sumario: str = "", regime: Regime = Regime.NENHUM) -> Acordao:
    secoes = {Secao.VOTO: ["Voto."]}
    if sumario:
        secoes[Secao.SUMARIO] = [sumario]
    return Acordao(
        ref=RefAcordao(numero=1, ano=2024, colegiado=Colegiado.PLENARIO),
        key="K1",
        data_sessao=date(2024, 3, 6),
        relator="Ministro Fulano",
        assunto=assunto,
        regime=regime,
        secoes=secoes,
    )


def test_regime_marcado_entra():
    assert no_recorte(_acordao(regime=Regime.LEI_14133))
    assert no_recorte(_acordao(regime=Regime.AMBOS))


def test_licitacao_no_assunto_ou_sumario_entra():
    assert no_recorte(_acordao(assunto="Representação sobre pregão eletrônico"))
    assert no_recorte(_acordao(sumario="Ata de registro de preços. Adesão."))
    assert no_recorte(_acordao(assunto="Contratação por inexigibilidade"))


def test_pessoal_e_contrato_solto_ficam_fora():
    assert not no_recorte(_acordao(assunto="Ato de aposentadoria."))
    assert not no_recorte(_acordao(assunto="Tomada de contas especial. Contrato de repasse."))


def test_jsonl_ida_e_volta(tmp_path):
    original = _acordao(assunto="Pregão", regime=Regime.LEI_8666)
    caminho = tmp_path / "sub" / "acordaos.jsonl"
    assert gravar_jsonl([original, original], caminho) == 2
    assert list(ler_jsonl(caminho, Acordao)) == [original, original]
