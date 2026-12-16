"""Guarda as duas páginas da RSSSF com o Knockout Championship das Ilhas Salomão (solom2011, solom2012) em
data/coleta/sol-copa/rsssf/: copiadas de data/coleta/sol-1/rsssf/ (a liga), ou baixadas se faltarem.

Uso: python coleta/sol-copa/baixar_rsssf.py
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta"
DEST = DADOS / "sol-copa" / "rsssf"
LIGA = DADOS / "sol-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for p in ("solom2011.html", "solom2012.html"):
        if not (DEST / p).exists() and (LIGA / p).exists():
            shutil.copy2(LIGA / p, DEST / p)
        b = pegar(BASE + p, DEST / p, espera=2.0)
        print(p, "-" if b is None else len(b))


if __name__ == "__main__":
    main()
