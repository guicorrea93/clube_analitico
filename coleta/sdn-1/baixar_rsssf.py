"""Baixa as páginas da RSSSF do campeonato nacional do Sudão para data/coleta/sdn-1/rsssf/: a lista de campeões
(tabless/soedchamp.html) e as páginas de temporada que ela liga (soed66, soed92 ... soed94, soed98, soed99, soed00 ...
soed09, soed2010 ... soed2026). Ficam de fora o jogo de 1934 (soed34) e a "Super league" de 2024 (soed2024), que não são
edições do campeonato.

Uso: python coleta/sdn-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "sdn-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
FORA = {"soed34.html", "soed2024.html"}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "soedchamp.html", PASTA / "soedchamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(soed\d+\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
