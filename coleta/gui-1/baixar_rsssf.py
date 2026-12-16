"""Baixa as páginas da RSSSF do campeonato nacional da Guiné para data/coleta/gui-1/rsssf/: a lista de campeões
(tablesg/guineachamp.html) e as páginas de temporada que ela liga (guinea56, guinea69, guinea88 ... guinea09,
guinea2010 ... guinea2026). A guinea56 (antes da independência) fica de fora da coleta, mas é baixada.

Uso: python coleta/gui-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "gui-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesg/"
FORA: set[str] = set()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "guineachamp.html", PASTA / "guineachamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(guinea\d+\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
