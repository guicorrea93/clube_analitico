"""Baixa as páginas da RSSSF do campeonato nacional do Congo (Brazzaville) para data/coleta/cgo-1/rsssf/: a lista de
campeões (tablesk/kongchamp.html) e as páginas de temporada que ela liga (kong31, kong76 ... kong98, kong00 ... kong09,
kong2010 ... kong2025). A de 1931 (Stanley Pool) é baixada mas fica fora das edições.

Uso: python coleta/cgo-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "cgo-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesk/"
FORA: set[str] = set()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "kongchamp.html", PASTA / "kongchamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(kong\d+a?\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
