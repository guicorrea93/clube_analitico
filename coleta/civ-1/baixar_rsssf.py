"""Baixa as páginas da RSSSF do campeonato nacional da Costa do Marfim para data/coleta/civ-1/rsssf/: a lista de
campeões (tablesi/ivochamp.html) e as páginas de temporada que ela liga (ivo64, ivo81 ... ivo99, ivo00 ... ivo09,
ivo2010 ... ivo2026). A era colonial (ivo52, ivo58) é baixada mas fica fora das edições.

Uso: python coleta/civ-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "civ-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesi/"
FORA = {"ivo2027.html"}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "ivochamp.html", PASTA / "ivochamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(ivo\d+\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
