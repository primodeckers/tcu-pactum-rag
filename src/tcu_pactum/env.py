"""Carrega o `.env` da raiz do repositório, se existir."""

from __future__ import annotations

from pathlib import Path

_RAIZ = Path(__file__).resolve().parents[2]
_carregou = False


def carregar_dotenv() -> None:
    """Idempotente. Sem python-dotenv instalado, não faz nada."""
    global _carregou
    if _carregou:
        return
    _carregou = True
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    load_dotenv(_RAIZ / ".env", override=False)
