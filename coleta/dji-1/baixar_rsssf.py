"""Baixa as páginas da RSSSF do campeonato do Djibuti para data/coleta/dji-1/rsssf/: a lista de campeões
(tablesd/djichamp.html) e as páginas de temporada (dji87, dji88, dji91, dji01 ... dji09, dji2010 ... dji2026), que as
próprias páginas ligam ("1988.", "2001/02.").

Não existem (404, visto em 24/12/2026): dji89, dji90, dji92 a dji00, dji2000, dji2001 e dji2027. 1989, 1990, 1992 e
1993 não foram disputados; de 1994 a 1999/00 a RSSSF só tem o campeão na lista.

Uso: python coleta/dji-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "dji-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesd/"
# a lista não liga as páginas de temporada: todas pelo nome (as de 1987, 1988 e 1991 e as de 2000/01 em diante)
PAGINAS = (["dji87.html", "dji88.html", "dji91.html"] + [f"dji{a % 100:02d}.html" for a in range(2001, 2010)]
           + [f"dji{a}.html" for a in range(2010, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "djichamp.html", PASTA / "djichamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(dji\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(dji\d+\.html)', _txt(x), re.I)) - vistas
