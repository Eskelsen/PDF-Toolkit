"""Renderiza HTML → PDF via chromium headless.

Mesma engine (HeadlessChrome + Skia/PDF) usada em PDFs comerciais modernos.
Suporta flexbox, gap, web fonts e CSS atual — diferente do wkhtmltopdf.
"""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


def _chromium_bin() -> str:
    for name in ("chromium", "chromium-browser", "google-chrome", "chrome"):
        if shutil.which(name):
            return name
    raise RuntimeError(
        "chromium não encontrado no PATH. Instale chromium ou google-chrome."
    )


def html_to_pdf(html_path: Path, pdf_path: Path) -> Path:
    """Converte um HTML local em PDF, retornando o caminho do PDF gerado."""
    html_path = Path(html_path).resolve()
    pdf_path = Path(pdf_path).resolve()
    pdf_path.parent.mkdir(parents=True, exist_ok=True)

    subprocess.run(
        [
            _chromium_bin(),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            "--virtual-time-budget=10000",
            f"--print-to-pdf={pdf_path}",
            f"file://{html_path}",
        ],
        check=True,
    )
    return pdf_path


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3:
        print("uso: render_pdf.py <input.html> <output.pdf>", file=sys.stderr)
        sys.exit(2)
    out = html_to_pdf(Path(sys.argv[1]), Path(sys.argv[2]))
    print(out)
