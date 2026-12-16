import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "revisar_golden",
    Path(__file__).resolve().parents[1] / "scripts" / "revisar_golden.py",
)
revisar = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(revisar)


def test_so_duvida_entra_na_fila():
    itens = [
        {"id": "a", "juiz": {"veredicto": "duvida"}},
        {"id": "b", "juiz": {"veredicto": "aceita"}},
    ]
    assert [i["id"] for i in revisar.duvidosos(itens)] == ["a"]


def test_revisor_canonico():
    assert revisar.canonico(["Rene"]) == "Renê Estevam Deckers"
    assert revisar.canonico(["Elisangela"]) == "Elisangela Osório"
    assert revisar.canonico(["Alexandre", "Ferreira", "Ponte"]) == "Alexandre Ferreira Ponte"


def test_resumo_consenso_e_divergencia():
    itens = [{"id": "a"}, {"id": "b"}, {"id": "c"}]
    reviews = [
        {"id": "a", "revisor": "Renê Estevam Deckers", "decisao": "aprovar"},
        {"id": "a", "revisor": "Elisangela Osório", "decisao": "aprovar"},
        {"id": "b", "revisor": "Alexandre Ferreira Ponte", "decisao": "aprovar"},
        {"id": "b", "revisor": "Renê Estevam Deckers", "decisao": "rejeitar"},
    ]
    texto = "\n".join(revisar.resumo(itens, reviews))
    assert "a: consenso aprovar" in texto
    assert "b: divergência" in texto
    assert "c: sem revisão" in texto
