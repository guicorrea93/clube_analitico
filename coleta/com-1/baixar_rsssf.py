"""Baixa as páginas da RSSSF do campeonato nacional de Comores para data/coleta/com-1/rsssf/: a lista de campeões
(tablesc/comochamp.html) e as páginas de temporada (como00 ... como09, como2010 ... como2027). De 1979/80 a 1998/99 não
há página (como95 a como99 dão 404): a RSSSF só tem o campeão na lista. A como2027 (2026/27, em andamento) dá 404 (visto
em 23/12/2026). As páginas de 2011, 2013, 2014, 2016 e 2017 vêm em UTF-16 (com BOM); as outras, em latin-1.

Uso: python coleta/com-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "com-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesc/"
# a lista liga as páginas de temporada: todas pelo nome (as que não existem dão 404 e ficam de fora)
PAGINAS = ([f"como{a % 100:02d}.html" for a in range(2000, 2010)] + [f"como{a}.html" for a in range(2010, 2028)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "comochamp.html", PASTA / "comochamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(como\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(como\d+\.html)', _txt(x), re.I)) - vistas
