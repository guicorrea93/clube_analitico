"""Baixa as páginas da RSSSF do campeonato de São Tomé e Príncipe para data/coleta/stp-1/rsssf/: a lista de campeões
(tabless/saotomechamp.html) e as páginas de temporada (saotome76 ... saotome99, saotome00 ... saotome09, saotome2011 ...
saotome2027). A lista liga 36 páginas; muitas não existem (77, 78, 91, 92, 93, 96, 98, 02, 05, 07, 08, 2010, 2021 e 2027
dão 404: nesses anos a RSSSF só tem o campeão na lista, ou não houve campeonato). Fora da lista existem saotome83 (1983:
só torneios, "no Campeonato Nacional") e saotome2020 (2020: só taças); são baixadas, mas ficam de fora da coleta, como as
páginas de 1986/87 (sem campeonato nacional) e de 1997 ("not awarded") (decisões do Guilherme, 24/12/2026).

Uso: python coleta/stp-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "stp-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
# a lista liga só parte das páginas de temporada: todas pelo nome (as que não existem dão 404 e ficam de fora)
PAGINAS = ([f"saotome{a % 100:02d}.html" for a in range(1976, 2010)] + [f"saotome{a}.html" for a in range(2010, 2028)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "saotomechamp.html", PASTA / "saotomechamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(saotome\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(saotome\d+\.html)', _txt(x), re.I)) - vistas
