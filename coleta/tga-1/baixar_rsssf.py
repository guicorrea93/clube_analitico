"""Baixa as páginas da RSSSF de Tonga para data/coleta/tga-1/rsssf/ (lista de campeões e páginas por temporada).
As páginas de Tonga ficam em tablest/ (não em tablesa/). Não existem páginas para 1974, 1976-77, 1980, 1986-87, 1992-93,
1995-97, 2001, 2004, 2005, 2007, 2008, 2010, 2011/12 (tonga2012), 2024, 2025 e 2026 (as que faltam voltam 404 e ficam de
fora). O nome da página nem sempre é o ano da edição: tonga70 = 1969/70, tonga71 = 1970/71, tonga72 = 1971/72, tonga78 =
1977/78, tonga81 = 1980/81, tonga2011 = 2010/11, tonga2014 = 2013/14. Não baixa de novo o que já tem.

Uso: python coleta/tga-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "tga-1" / "rsssf"
BASE = "https://www.rsssf.org/tablest/"
PAGINAS = (["tongachamp.html"]
           + [f"tonga{a:02d}.html" for a in (70, 71, 72, 75, 78, 79, 81, 82, 83, 84, 85, 88, 89, 90, 91, 94, 98, 99, 0, 2, 3, 6, 9)]
           + [f"tonga{a}.html" for a in (2011, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023)])


def main() -> None:
    for p in PAGINAS:
        b = pegar(BASE + p, DEST / p, espera=2.0)
        print(p, "-" if b is None else len(b), flush=True)


if __name__ == "__main__":
    main()
