"""Embeddings. O E5 quebra se faltar o prefixo query/passage, e não avisa. Ver PREFIXOS."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

PREFIXOS: dict[str, tuple[str, str]] = {
    "intfloat/multilingual-e5-large": ("query: ", "passage: "),
    "intfloat/multilingual-e5-large-instruct": (
        "Instruct: Dada uma pergunta jurídica, recupere trechos de acórdãos que a respondem\n"
        "Query: ",
        "",
    ),
    "BAAI/bge-m3": ("", ""),
}


class Embedder(Protocol):
    dimensao: int

    def embedar_consultas(self, textos: Sequence[str]) -> list[list[float]]: ...

    def embedar_documentos(self, textos: Sequence[str]) -> list[list[float]]: ...


class EmbedderST:
    """sentence-transformers. Precisa do extra `gpu`."""

    def __init__(
        self,
        modelo: str,
        dispositivo: str | None = None,
        lote: int = 32,
        prefixo_consulta: str | None = None,
        prefixo_documento: str | None = None,
        fp16: bool = False,
    ) -> None:
        from sentence_transformers import SentenceTransformer

        self._modelo = SentenceTransformer(modelo, device=dispositivo)
        if fp16:
            self._modelo.half()
        dimensao = getattr(self._modelo, "get_embedding_dimension", None)
        self.dimensao = (dimensao or self._modelo.get_sentence_embedding_dimension)()
        padrao = PREFIXOS.get(modelo, ("", ""))
        self._pref_consulta = padrao[0] if prefixo_consulta is None else prefixo_consulta
        self._pref_documento = padrao[1] if prefixo_documento is None else prefixo_documento
        self._lote = lote

    def _embedar(self, textos: Sequence[str], prefixo: str) -> list[list[float]]:
        vetores = self._modelo.encode(
            [prefixo + t for t in textos],
            batch_size=self._lote,
            normalize_embeddings=True,
            show_progress_bar=len(textos) > 1000,
        )
        return vetores.tolist()

    def embedar_consultas(self, textos: Sequence[str]) -> list[list[float]]:
        return self._embedar(textos, self._pref_consulta)

    def embedar_documentos(self, textos: Sequence[str]) -> list[list[float]]:
        return self._embedar(textos, self._pref_documento)
