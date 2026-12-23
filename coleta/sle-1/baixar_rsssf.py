"""Baixa as páginas da RSSSF do campeonato nacional de Serra Leoa para data/coleta/sle-1/rsssf/: a lista de campeões
(tabless/sierchamp.html) e as páginas de temporada (sier80 ... sier99, sier00 ... sier09, sier2010 ... sier2027), pelo
nome (a lista não liga as páginas de temporada). As que não existem (sier83, 86, 87, 88, 96, 97, 2015, 2022: 404) e
as de fora do escopo (os torneios de 1967/68, 1975 e 1977, as de 2002/03, 2003/04, 2016 a 2018 e a 2026/27, em
andamento) são baixadas quando existem, mas ficam fora da coleta (decisão do Guilherme, 23/12/2026).

Uso: python coleta/sle-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "sle-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
# a página "sierYY" até 2009 e "sierYYYY" de 2010 em diante; as de 1967/68 a 1979 (os nacionais não oficiais) também
PAGINAS = (["sierchamp.html"] + [f"sier{a % 100:02d}.html" for a in range(1967, 2010)]
           + [f"sier{a}.html" for a in range(2010, 2028)])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for p in PAGINAS:
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
