"""Baixa as páginas da RSSSF do campeonato nacional do Lesoto para data/coleta/les-1/rsssf/: a lista de campeões
(tablesl/lesochamp.html) e as páginas de temporada que a lista liga (leso88, leso89, leso92 ... leso99, leso00 ...
leso09, leso2010 ... leso2027). A leso97 existe sem link (só o play-off da B Division). leso87, leso90, leso91, leso95,
leso96 e leso2022 não existem (404, visto em 23/12/2026). A leso2027 (2026/27, em andamento) e as leso54 e leso59 (a era
colonial: jogos do Mabeoana em 1954, ligados pela leso88) são baixadas, mas ficam de fora da coleta.

Uso: python coleta/les-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "les-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesl/"
# as páginas que existem (a lista não liga a leso97)
PAGINAS = ([f"leso{a % 100:02d}.html" for a in (1988, 1989, 1992, 1993, 1994, 1997, 1998, 1999)]
           + [f"leso{a % 100:02d}.html" for a in range(2000, 2010)]
           + [f"leso{a}.html" for a in range(2010, 2028) if a != 2022])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "lesochamp.html", PASTA / "lesochamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(leso\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(leso\d+\.html)', _txt(x), re.I)) - vistas
