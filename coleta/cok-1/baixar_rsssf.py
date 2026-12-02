"""Baixa as páginas da RSSSF das Ilhas Cook para data/coleta/cok-1/rsssf/ (lista de campeões, lista de copas e as páginas
por temporada). Os arquivos de 1999 a 2006 têm o nome do ano seguinte ao da temporada (cook00 = 1999/00, cook01 = 2000 ...
cook06 = 2005, cook06a = 2006); de 2009 em diante, cookAAAA. Não baixa de novo o que já tem.

Uso: python coleta/cok-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "cok-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesc/"
PAGINAS = (["cookchamp.html", "cookcuphist.html", "cook84.html", "cook99.html"]
           + [f"cook{a:02d}.html" for a in range(0, 10)] + ["cook06a.html"]
           + [f"cook{a}.html" for a in range(2010, 2027)])


def main() -> None:
    for p in PAGINAS:
        b = pegar(BASE + p, DEST / p, espera=2.0)
        print(p, "-" if b is None else len(b), flush=True)


if __name__ == "__main__":
    main()
