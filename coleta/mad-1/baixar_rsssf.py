"""Baixa as páginas da RSSSF do campeonato nacional de Madagascar para data/coleta/mad-1/rsssf/: a lista de campeões
(tablesm/madagchamp.html), a dos campeões regionais (madag-regchamp.html, só consulta) e as páginas de temporada que
existem (madag92, madag98, madag99, madag00 ... madag09, madag2010 ... madag2026; as antigas madag35, 36 e 37, do
campeonato de Antananarivo, ficam fora do escopo, mas são baixadas). As outras (madag56, 60, 70, 80, 85, 88 a 91, 93 a
97, madag1993 ...) dão 404 (visto em 23/12/2026).

Uso: python coleta/mad-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "mad-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesm/"
# a lista liga só parte das páginas de temporada, e as páginas ligam a anterior e a seguinte: todas pelo nome
PAGINAS = (["madag-regchamp.html", "madag35.html", "madag36.html", "madag37.html", "madag92.html", "madag98.html",
            "madag99.html"] + [f"madag{a % 100:02d}.html" for a in range(2000, 2010)]
           + [f"madag{a}.html" for a in range(2010, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "madagchamp.html", PASTA / "madagchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(madag[\w-]*\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(madag[\w-]*\.html)', _txt(x), re.I)) - vistas
