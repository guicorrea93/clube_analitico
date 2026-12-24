"""Baixa as páginas da RSSSF do campeonato nacional da Eritreia para data/coleta/eri-1/rsssf/: a lista de campeões
(tablese/eritchamp.html), as páginas de temporada que ela liga (erit36 ... erit50 da era colonial, erit94 ... erit09,
erit2011 ... erit2026), a de fundação dos clubes (eritfound.html) e a da copa (eritcuphist.html).

As páginas da era colonial (1936 a 1950), a erit94 ("First Division Champions in Agordat", campeão "not known") e a
erit2020 (4 resultados, campeão "not known") são baixadas, mas ficam de fora da coleta (decisões do Guilherme,
24/12/2026). As da era colonial e a erit2020 são citadas no relatório.

Uso: python coleta/eri-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "eri-1" / "rsssf"
BASE = "https://www.rsssf.org/tablese/"
# as páginas que a lista liga (visto em 24/12/2026) e as duas de apoio
PAGINAS = (["eritfound.html", "eritcuphist.html"]
           + [f"erit{a % 100:02d}.html" for a in (1936, 1938, 1939, 1944, 1945, 1947, 1949, 1950)]
           + [f"erit{a % 100:02d}.html" for a in (1994, 1996, 1997, 1998, 1999, 2000, 2001, 2005, 2006, 2007, 2008, 2009)]
           + [f"erit{a}.html" for a in (2011, 2012, 2013, 2019, 2020, 2024, 2025, 2026)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "eritchamp.html", PASTA / "eritchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(erit\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(erit\d+\.html)', _txt(x), re.I)) - vistas
