"""Baixa da RSSSF as páginas do 3º nível uruguaio para data/coleta/uru-3/rsssf/: as listas de campeões (uru3champ.html:
Intermedia de 1942-1971 e Segunda División Amateur de 1972 em diante; uruexchamp.html: División Extra, o 3º nível até 1941)
e as páginas anuais do 3º nível de 1999 a 2008/09 (uru3-99, uru3-00 ... uru3-06, uru3-08, uru3-09). Os outros anos com
jogos (1994, 1996-1998, 2009/10 em diante) estão nas páginas anuais da 1ª divisão, já baixadas pela uru-1
(data/coleta/uru-1/rsssf/, só leitura).

Uso: python coleta/uru-3/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "uru-3" / "rsssf"
URL = "https://www.rsssf.org/tablesu/{}.html"
PAGINAS = ["uru3champ", "uruexchamp", "uru3-99"] + [f"uru3-{a:02d}" for a in range(0, 7)] + ["uru3-08", "uru3-09"]

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for p in PAGINAS:
        b = pegar(URL.format(p), PASTA / f"{p}.html")
        print(f"{p}:{'404' if b is None else len(b)}", end="  ", flush=True)
    print()
