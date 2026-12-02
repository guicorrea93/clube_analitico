"""Baixa as páginas da RSSSF de Vanuatu para data/coleta/van-1/rsssf/ (lista de campeões e páginas por temporada). Cada
página traz a liga de Port Vila da temporada e o campeonato nacional do ano em que ela termina (vanuatu2016 = Port Vila
2015/16 e o nacional de 2016; vanuatu09 = 2009/10). Não existem vanuatu94-97, 99, 01, 10 nem vanuatu2008-2010. Não baixa
de novo o que já tem.

Uso: python coleta/van-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "van-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesv/"
PAGINAS = (["vanuatuchamp.html"] + [f"vanuatu{a:02d}.html" for a in (98, 0, 2, 3, 4, 5, 6, 7, 8, 9)]
           + [f"vanuatu{a}.html" for a in range(2011, 2027)])


def main() -> None:
    for p in PAGINAS:
        b = pegar(BASE + p, DEST / p, espera=2.0)
        print(p, "-" if b is None else len(b), flush=True)


if __name__ == "__main__":
    main()
