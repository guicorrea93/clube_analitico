"""Baixa as páginas da RSSSF do campeonato nacional da Gâmbia para data/coleta/gam-1/rsssf/: a lista de campeões
(tablesg/gambchamp.html) e as páginas de temporada que ela liga (gamb40 ... gamb99, gamb00 ... gamb09, gamb3-2010,
gamb2011 ... gamb2026), mais as que existem sem link (gamb52, gamb70, gamb79, gamb80, gamb85, gamb92). As páginas da era
colonial (gamb40 a gamb60) e as de 1965/66 a 1993/94 (que só trazem participantes, a copa ou a 2ª divisão) são baixadas,
mas a coleta só usa a lista nesses anos (decisão do Guilherme, 23/12/2026).

Uso: python coleta/gam-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "gam-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesg/"
# a lista liga a maioria das páginas; as sem link vão pelo nome (a de 2009/10 é a "gamb3-2010")
PAGINAS = ([f"gamb{a % 100:02d}.html" for a in (1940, 1952, 1955, 1956, 1960, 1968, 1970, 1975, 1976, 1979, 1980, 1983,
                                                 1985, 1989, 1992)]
           + [f"gamb{a % 100:02d}.html" for a in range(1995, 2010)] + ["gamb3-2010.html"]
           + [f"gamb{a}.html" for a in range(2011, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "gambchamp.html", PASTA / "gambchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(gamb[\d-]+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(gamb[\d-]+\.html)', _txt(x), re.I)) - vistas
