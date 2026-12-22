"""Guarda em data/coleta/cok-copa/rsssf/ as páginas da RSSSF com a Cook Islands Cup (o Knock-Out Tournament de
Rarotonga): a lista de campeões (cookcuphist) e as páginas de temporada (cook84 a cook2026), copiadas de
data/coleta/cok-1/rsssf/ (a liga) ou baixadas se faltarem.

Uso: python coleta/cok-copa/baixar_rsssf.py
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta"
DEST = DADOS / "cok-copa" / "rsssf"
LIGA = DADOS / "cok-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesc/"
PAGINAS = ["cookcuphist", "cook84", "cook99", "cook00", "cook03", "cook04", "cook06a", "cook07", "cook09"] + \
          [f"cook{a}" for a in range(2010, 2027)]


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for p in PAGINAS:
        arq = DEST / f"{p}.html"
        if not arq.exists() and (LIGA / arq.name).exists():
            shutil.copy2(LIGA / arq.name, arq)
        b = pegar(BASE + arq.name, arq, espera=2.0)
        print(arq.name, "-" if b is None else len(b))


if __name__ == "__main__":
    main()
