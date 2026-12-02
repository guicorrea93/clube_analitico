"""Baixa as páginas da RSSSF de Samoa para data/coleta/sam-1/rsssf/ (lista de campeões e páginas por temporada). O nome do
arquivo nem sempre é o ano da temporada: samoa2010 = 2009/10, samoa2011 = 2010/11, samoa2013 = 2012/13, samoa2015 = 2014/15,
samoa2023 = 2022, samoa2024 = 2023, samoa2025 = 2024, samoa2025a = 2025. Não existem páginas para 1979-83, 1986-96, 2011/12
e 2013/14. Não baixa de novo o que já tem.

Uso: python coleta/sam-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "sam-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
PAGINAS = (["samoachamp.html", "samoa84.html", "samoa85.html", "samoa97.html", "samoa98.html", "samoa99.html"]
           + [f"samoa{a:02d}.html" for a in range(0, 9)]
           + [f"samoa{a}.html" for a in (2010, 2011, 2013, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2023, 2024, 2025)]
           + ["samoa2025a.html", "samoa2026.html"])


def main() -> None:
    for p in PAGINAS:
        b = pegar(BASE + p, DEST / p, espera=2.0)
        print(p, "-" if b is None else len(b), flush=True)


if __name__ == "__main__":
    main()
