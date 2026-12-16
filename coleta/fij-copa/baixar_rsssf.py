"""Guarda em data/coleta/fij-copa/rsssf/ as páginas da RSSSF com a FACT (Fiji FA Cup Tournament): a lista de campeões
(fijicuphist) e as páginas de temporada de 1991 a 2026, copiadas de data/coleta/fij-1/rsssf/ (a liga) ou baixadas se
faltarem (fiji91, fiji95 e fiji96 não estavam lá).

Uso: python coleta/fij-copa/baixar_rsssf.py
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta"
DEST = DADOS / "fij-copa" / "rsssf"
LIGA = DADOS / "fij-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesf/"
PAGINAS = ["fijicuphist"] + [f"fiji{a % 100:02d}" for a in range(1991, 2010) if a not in (1994,)] + \
          [f"fiji{a}" for a in range(2010, 2027) if a != 2021]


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
