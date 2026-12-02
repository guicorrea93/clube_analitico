"""Baixa as páginas da RSSSF do campeonato nacional da RD Congo para data/coleta/cod-1/rsssf/: a lista de campeões
(tablesz/zairechamp.html) e as páginas de temporada que ela liga (zaire64 ... zaire74, zaire84, zaire88, zaire90, zaire94,
zaire97 ... zaire99, zaire00 ... zaire09). Os campeonatos regionais (zaire-regchamp) ficam de fora.

Uso: python coleta/cod-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "cod-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesz/"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "zairechamp.html", PASTA / "zairechamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(zaire\d+\.html)', t, re.I))
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
