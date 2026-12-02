"""Baixa as páginas da RSSSF do campeonato nacional do Mali para data/coleta/mli-1/rsssf/: a lista de campeões
(tablesm/malichamp.html) e as páginas de temporada que ela liga (mali81, mali84 ... mali99, mali00 ... mali09,
mali2010 ... mali2026). Ficam de fora a era colonial (mali57) e 2026/27 (mali2027, em andamento).

Uso: python coleta/mli-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "mli-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesm/"
FORA = {"mali57.html", "mali2027.html"}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "malichamp.html", PASTA / "malichamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(mali\d+\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
