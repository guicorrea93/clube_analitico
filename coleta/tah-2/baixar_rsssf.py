"""Páginas da RSSSF da 2ª divisão de Tahiti (tah-2) em data/coleta/tah-2/rsssf/: as páginas de temporada da tah-1
(data/coleta/tah-1/rsssf/, copiadas quando existem; a 2ª divisão está no fim de cada página e as barragens e os playoffs
mistos na seção da 1ª divisão) e a tahiti65.html (1965), que só a pesquisa de 22/12/2026 tinha baixado.

Uso: python coleta/tah-2/baixar_rsssf.py
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
DEST = RAIZ / "data" / "coleta" / "tah-2" / "rsssf"
TAH1 = RAIZ / "data" / "coleta" / "tah-1" / "rsssf"
BASE = "https://www.rsssf.org/tablest/"
PAGINAS = ["tahitichamp", "tahiti65", "tahiti68", "tahiti69", "tahiti70", "tahiti71", "tahiti85", "tahiti00", "tahiti02",
           "tahiti03", "tahiti04", "tahiti05", "tahiti06", "tahiti07", "tahiti08", "tahiti09",
           *[f"tahiti{a}" for a in (2010, *range(2012, 2028))]]


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for p in PAGINAS:
        dest = DEST / f"{p}.html"
        if not dest.exists() and (TAH1 / f"{p}.html").exists():
            shutil.copyfile(TAH1 / f"{p}.html", dest)
        b = pegar(f"{BASE}{p}.html", dest, espera=2.0)
        print(p, "-" if b is None else len(b))


if __name__ == "__main__":
    main()
