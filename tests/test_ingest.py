import csv
from datetime import date

from tcu_pactum.ingest.csv_tcu import ler_acordaos, ler_jurisprudencia_selecionada
from tcu_pactum.ingest.html import html_para_paragrafos
from tcu_pactum.ingest.regime import detectar_regime
from tcu_pactum.schema import Colegiado, Regime, Secao

HTML_VOTO = (
    '<p class="tCU_-_Epígrafe">VOTO</p>'
    '<p class="tCU_-_Ac_-_item_9_-_§§">2. A exigência de &quot;atestado&quot; foi\n'
    "   excessiva.</p><p></p><br>"
    "<p>3. Aplica-se a Lei nº 8.666/1993.<script>x()</script></p>"
)


def test_html_para_paragrafos():
    assert html_para_paragrafos(HTML_VOTO) == [
        "VOTO",
        '2. A exigência de "atestado" foi excessiva.',
        "3. Aplica-se a Lei nº 8.666/1993.",
    ]
    assert html_para_paragrafos(None) == []


def test_detectar_regime():
    assert detectar_regime("art. 67 da Lei 8.666/93") == Regime.LEI_8666
    assert detectar_regime("na Lei nº 14.133, de 2021") == Regime.LEI_14133
    assert detectar_regime("a nova Lei de Licitações") == Regime.LEI_14133
    assert detectar_regime("Lei 8666/1993 e Lei 14133/2021") == Regime.AMBOS
    assert detectar_regime("Lei 10.520/2002") == Regime.NENHUM


def _csv(tmp_path, nome, colunas, linhas, sep="|"):
    caminho = tmp_path / nome
    with caminho.open("w", encoding="utf-8", newline="") as f:
        escritor = csv.writer(f, delimiter=sep)
        escritor.writerow(colunas)
        escritor.writerows(linhas)
    return caminho


def test_ler_acordaos_filtra_situacao_e_relacao(tmp_path):
    colunas = ["KEY", "TIPO", "NUMACORDAO", "ANOACORDAO", "COLEGIADO", "DATASESSAO", "RELATOR",
               "SITUACAO", "RELATORIO", "VOTO", "ACORDAO"]
    linhas = [
        ["K1", "ACÓRDÃO", "225", "2023", "Plenário", "15/02/2023", "AROLDO CEDRAZ",
         "OFICIALIZADO", "<p>Relato.</p>", HTML_VOTO, "<p>9.1. conhecer</p>"],
        ["K2", "ACÓRDÃO", "10", "2023", "Plenário", "15/02/2023", "X", "SIGILOSO", "", "", ""],
        ["K3", "ACÓRDÃO DE RELAÇÃO", "11", "2023", "Plenário", "15/02/2023", "X",
         "OFICIALIZADO", "", "", ""],
    ]
    acordaos = list(ler_acordaos(_csv(tmp_path, "ac.csv", colunas, linhas)))
    assert len(acordaos) == 1
    a = acordaos[0]
    assert a.ref.chave == "225/2023-Plenário"
    assert a.ref.colegiado == Colegiado.PLENARIO
    assert a.data_sessao == date(2023, 2, 15)
    assert a.regime == Regime.LEI_8666
    assert a.secoes[Secao.ACORDAO] == ["9.1. conhecer"]
    assert set(a.secoes) == {Secao.RELATORIO, Secao.VOTO, Secao.ACORDAO}


def test_ler_jurisprudencia_selecionada(tmp_path):
    colunas = ["KEY", "NUMACORDAO", "ANOACORDAO", "COLEGIADO", "ENUNCIADO", "EXCERTO", "AREA",
               "DATASESSAOFORMATADA"]
    linhas = [["J1", "1234", "2022", "Segunda Câmara", "É irregular...", "<p>trecho</p>",
               "Licitação", "10/05/2022"]]
    (e,) = ler_jurisprudencia_selecionada(_csv(tmp_path, "js.csv", colunas, linhas, sep=";"))
    assert e.ref.colegiado == Colegiado.SEGUNDA_CAMARA
    assert e.excerto == "trecho"
    assert e.data_sessao == date(2022, 5, 10)
