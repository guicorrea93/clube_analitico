"""Baixa as páginas da RSSSF do campeonato nacional do Togo para data/coleta/tog-1/rsssf/: a lista de campeões
(tablest/togochamp.html) e as páginas de temporada que a lista e as próprias páginas ligam (togo33 ... togo99, togo00 ...
togo09, togo2012 ... togo2026). As da era colonial (togo33, togo53, togo57, togo59, togo61) são baixadas, mas ficam de
fora da coleta (decisão do Guilherme, 23/12/2026: começar em 1961). Não existem (404, visto em 22/12/2026): togo62 a
togo76, togo78, togo82, togo86, togo87, togo91, togo98, togo2008, togo2010, togo2011 e togo2017.

Uso: python coleta/tog-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "tog-1" / "rsssf"
BASE = "https://www.rsssf.org/tablest/"
# as páginas que a lista liga, e as duas que só a navegação liga (togo59, togo61)
PAGINAS = ([f"togo{a:02d}.html" for a in (33, 53, 57, 59, 61, 79, 80, 81, 83, 84, 85, 88, 89, 90, 92, 93, 94, 95, 96,
                                           97, 99, 0, 1, 2, 3, 5, 6, 7, 9)]
           + [f"togo{a}.html" for a in (2012, 2013, 2014, 2015, 2016, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025,
                                         2026)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "togochamp.html", PASTA / "togochamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(togo\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(togo\d+\.html)', _txt(x), re.I)) - vistas
