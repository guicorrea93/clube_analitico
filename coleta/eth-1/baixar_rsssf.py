"""Baixa as páginas da RSSSF do campeonato nacional da Etiópia para data/coleta/eth-1/rsssf/: a lista de campeões
(tablese/ethichamp.html) e as páginas de temporada que ela liga (ethi39 e ethi40, a era italiana; ethi44 ... ethi99,
ethi00 ... ethi09 e ethi2010 ... ethi2027). As páginas da era italiana (1938/39 e 1939/40) e a da 2026/27 (em andamento)
são baixadas, mas ficam de fora da coleta (decisão do Guilherme, 23/12/2026).

Uso: python coleta/eth-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "eth-1" / "rsssf"
BASE = "https://www.rsssf.org/tablese/"
# as páginas que a lista liga (de 1944 a 1997 só algumas existem) e as da National League pelo nome
PAGINAS = ([f"ethi{a % 100:02d}.html" for a in range(1998, 2010)] + [f"ethi{a}.html" for a in range(2010, 2028)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "ethichamp.html", PASTA / "ethichamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(ethi\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(ethi\d+\.html)', _txt(x), re.I)) - vistas
