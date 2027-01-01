"""Gera docs/RELATORIO.pdf a partir de docs/RELATORIO.md (markdown-it + Edge/Chrome sem cabeça).

Uso, na raiz:
  .venv/Scripts/python.exe scripts/gerar_pdf_relatorio.py
Não instala nada: precisa do markdown-it (já no ambiente) e do Edge ou Chrome instalado.
"""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

from markdown_it import MarkdownIt

RAIZ = Path(__file__).resolve().parents[1]
FONTE = RAIZ / "docs" / "RELATORIO.md"
SAIDA = RAIZ / "docs" / "RELATORIO.pdf"
NAVEGADORES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]
CSS = """
@page { size: A4; margin: 22mm 20mm; }
body { font-family: 'Times New Roman', serif; font-size: 11.5pt; line-height: 1.45; color: #111; }
h1 { font-size: 19pt; margin: 0 0 6pt; } h2 { font-size: 14pt; margin: 18pt 0 6pt; }
h3 { font-size: 12pt; margin: 12pt 0 4pt; } p, li { text-align: justify; }
table { border-collapse: collapse; margin: 8pt 0; font-size: 9.5pt; width: 100%; page-break-inside: avoid; }
th, td { border: 1px solid #888; padding: 3pt 5pt; vertical-align: top; } th { background: #eee; }
code { font-family: Consolas, monospace; font-size: 9.5pt; } blockquote { margin: 6pt 0 6pt 10pt; padding-left: 8pt; border-left: 3px solid #bbb; color: #333; }
h2, h3 { page-break-after: avoid; }
"""


def main() -> None:
    md = MarkdownIt("commonmark", {"html": False}).enable("table")
    corpo = md.render(FONTE.read_text(encoding="utf-8"))
    html = f"<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{corpo}</body></html>"
    navegador = next((n for n in NAVEGADORES if n.exists()), None)
    if navegador is None:
        raise SystemExit("Edge ou Chrome não encontrado")
    with tempfile.TemporaryDirectory() as tmp:
        arq = Path(tmp) / "relatorio.html"
        arq.write_text(html, encoding="utf-8")
        subprocess.run(
            [str(navegador), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             f"--print-to-pdf={SAIDA}", arq.as_uri()],
            check=True, timeout=120,
        )
    print(f"gerou {SAIDA} ({SAIDA.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
