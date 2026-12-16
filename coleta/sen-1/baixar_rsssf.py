"""Baixa as páginas da RSSSF do campeonato nacional do Senegal para data/coleta/sen-1/rsssf/: a lista de campeões
(tabless/senechamp.html) e as páginas de temporada que ela liga (sene56 ... sene99, sene00 ... sene09, sene2010 ...
sene2027). As sene56 a sene59 (antes da independência) e a sene2027 (2026/27, em andamento) ficam de fora da coleta, mas
são baixadas.

Uso: python coleta/sen-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "sen-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
FORA: set[str] = set()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "senechamp.html", PASTA / "senechamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(sene\d+\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
