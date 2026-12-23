"""Baixa as páginas da RSSSF do campeonato da Guiné Equatorial para data/coleta/eqg-1/rsssf/: a lista de campeões
(tablese/eqguineachamp.html; o radical da pasta é "eqguinea", não "eqguichamp") e as páginas de temporada, que existem
nestes nomes (visto em 23/12/2026): eqguinea79, 87, 90, eqguineacup97 (a de 1997 tem esse nome), 98, 99, eqguinea00 a
eqguinea09 e eqguinea2010 a eqguinea2026. As da era colonial (eqguinea48, 52, 57, 61) e a eqguinea2021 (2020/21, não
disputada) são baixadas, mas ficam de fora da coleta (decisão do Guilherme, 23/12/2026). Os outros nomes de 1979 a 1997
dão 404.

Uso: python coleta/eqg-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "eqg-1" / "rsssf"
BASE = "https://www.rsssf.org/tablese/"
# a lista não liga as páginas de temporada: todas pelo nome
PAGINAS = (["eqguinea48.html", "eqguinea52.html", "eqguinea57.html", "eqguinea61.html", "eqguinea79.html",
            "eqguinea87.html", "eqguinea90.html", "eqguineacup97.html", "eqguinea98.html", "eqguinea99.html"]
           + [f"eqguinea{a % 100:02d}.html" for a in range(2000, 2010)]
           + [f"eqguinea{a}.html" for a in range(2010, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "eqguineachamp.html", PASTA / "eqguineachamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(eqguinea\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(eqguinea\d+\.html)', _txt(x), re.I)) - vistas
