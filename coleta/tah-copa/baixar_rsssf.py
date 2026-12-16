"""Guarda em data/coleta/tah-copa/rsssf/ as páginas da RSSSF com a copa da FTF (Coupe de Tahiti, Coupe de Polynésie, Coupe
Tahiti Nui): a lista de campeões (tahiticuphist) e as páginas de temporada (tahiti69 a tahiti2026), copiadas de
data/coleta/tah-1/rsssf/ (a liga) ou baixadas se faltarem.

Uso: python coleta/tah-copa/baixar_rsssf.py
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta"
DEST = DADOS / "tah-copa" / "rsssf"
LIGA = DADOS / "tah-1" / "rsssf"
BASE = "https://www.rsssf.org/tablest/"
PAGINAS = ["tahiticuphist", "tahiti69", "tahiti70", "tahiti85", "tahiti99"] + [f"tahiti{a:02d}" for a in range(0, 10)] + \
          [f"tahiti{a}" for a in range(2010, 2027)]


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
