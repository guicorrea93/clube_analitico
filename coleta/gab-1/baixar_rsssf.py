"""Baixa as páginas da RSSSF do campeonato nacional do Gabão para data/coleta/gab-1/rsssf/: a lista de campeões
(tablesg/gabchamp.html) e as páginas de temporada (gab77 ... gab99, gab00 ... gab09, gab2010 ... gab2026), que as
próprias páginas ligam ("1976/77", "1978/79" no pé de cada uma). A gab77 (1976/77: o torneio nacional foi anunciado e
nunca jogado) e a gab2024 (2023/24: "not held", só a 2ª divisão e torneios) são baixadas, mas ficam de fora da coleta
(decisão do Guilherme, 23/12/2026); a gab2021 não existe (2021: "not held").

Uso: python coleta/gab-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "gab-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesg/"
# a lista não liga as páginas de temporada: todas pelo nome (e as que as páginas ligam)
PAGINAS = ([f"gab{a % 100:02d}.html" for a in range(1977, 2010)] + [f"gab{a}.html" for a in range(2010, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "gabchamp.html", PASTA / "gabchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(gab\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(gab\d+\.html)', _txt(x), re.I)) - vistas
