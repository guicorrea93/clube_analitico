"""Baixa as páginas da RSSSF do campeonato nacional de Moçambique para data/coleta/moz-1/rsssf/: a lista de campeões
(tablesm/mozchamp.html) e as páginas de temporada (moz76 ... moz99, moz00 ... moz09, moz2010 ... moz2026), que a lista e
as próprias páginas ligam. A moz98 (a mini-liga não oficial de 1998) e a moz2020 (cancelada antes da 1ª rodada) são
baixadas, mas ficam de fora da coleta (decisão do Guilherme, 22/12/2026).

Uso: python coleta/moz-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "moz-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesm/"
# a lista não liga as páginas de temporada, e algumas páginas antigas não ligam a seguinte: todas pelo nome
PAGINAS = ([f"moz{a % 100:02d}.html" for a in range(1976, 2010)] + [f"moz{a}.html" for a in range(2010, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "mozchamp.html", PASTA / "mozchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(moz\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(moz\d+\.html)', _txt(x), re.I)) - vistas
