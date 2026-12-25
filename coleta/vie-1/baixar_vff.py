"""Baixa os PDFs da federação vietnamita (VFF) com a história de cada temporada, de 1980 a 1998
(https://www.vff.org.vn/uploads/docs/<ano>.pdf, a fonte que a Wikipédia cita nas tabelas), para data/cache/vff-vie-1/
(fora do git), e grava o texto de cada um em data/coleta/vie-1/vff/<ano>.txt (pdftotext -raw, do poppler; no Git Bash
do Windows vem em /mingw64/bin). Baixados em 25/12/2026 (pendências de fonte).

Uso: python coleta/vie-1/baixar_vff.py
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
sys.path.insert(0, str(AQUI))
from baixar import pegar  # noqa: E402
from vff import ARQUIVO, PASTA  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "vff-vie-1"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    pdftotext = shutil.which("pdftotext") or "pdftotext"
    PASTA.mkdir(parents=True, exist_ok=True)
    for tp, nome in ARQUIVO.items():
        pdf = CACHE / f"{nome}.pdf"
        b = pegar(f"https://www.vff.org.vn/uploads/docs/{nome}.pdf", pdf, espera=2.0)
        if not b or not b.startswith(b"%PDF"):
            print(tp, "sem o PDF")
            continue
        subprocess.run([pdftotext, "-raw", "-enc", "UTF-8", str(pdf), str(PASTA / f"{nome}.txt")], check=True)
        print(tp, len(b), "bytes ->", PASTA / f"{nome}.txt")
