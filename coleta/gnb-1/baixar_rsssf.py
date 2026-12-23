"""Baixa as páginas da RSSSF do campeonato nacional da Guiné-Bissau para data/coleta/gnb-1/rsssf/: a lista de campeões
(tablesg/gbischamp.html) e as páginas de temporada (gbis75 ... gbis97, gbis00 ... gbis09, gbis2010 ... gbis2026), que a
lista e as próprias páginas ligam. Não existem gbis98, gbis99 nem gbis2027 (1998 só tem o campeão dado pela federação;
1999 não foi disputado; 2026/27 está em andamento, visto em 23/12/2026).

Uso: python coleta/gnb-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "gnb-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesg/"
# a lista liga as páginas de temporada; algumas páginas antigas não ligam a seguinte: todas pelo nome
PAGINAS = ([f"gbis{a % 100:02d}.html" for a in range(1975, 1998)] + [f"gbis{a % 100:02d}.html" for a in range(2000, 2010)]
           + [f"gbis{a}.html" for a in range(2010, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "gbischamp.html", PASTA / "gbischamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(gbis\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(gbis\d+\.html)', _txt(x), re.I)) - vistas
