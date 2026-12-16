"""Guarda em data/coleta/ncl-copa/rsssf/ as páginas da RSSSF com a Coupe de Calédonie: a lista de finais (newcalcuphist),
a página própria da copa de 2008/09 (newcalcup09) e as páginas de temporada (newcal84 a newcal2026), copiadas de
data/coleta/ncl-1/rsssf/ (a liga) ou baixadas se faltarem.

Uso: python coleta/ncl-copa/baixar_rsssf.py
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta"
DEST = DADOS / "ncl-copa" / "rsssf"
LIGA = DADOS / "ncl-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesn/"
PAGINAS = ["newcalcuphist", "newcalcup09", "newcal84", "newcal85", "newcal97", "newcal98", "newcal99"] + \
          [f"newcal{a:02d}" for a in range(0, 10)] + [f"newcal{a}" for a in range(2009, 2027) if a != 2024]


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
