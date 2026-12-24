"""Baixa as páginas da RSSSF do campeonato do Sudão do Sul para data/coleta/ssd-1/rsssf/: a lista de campeões
(tablesz/zsoedhonours.html), a dos campeões regionais (tablesz/zsoed-regchamp.html, só consulta) e as páginas de
temporada (zsoed2011 ... zsoed2027; o número é o ano em que a temporada termina: zsoed2023 = "South Sudan 2022/23").
A zsoed2011 (o torneio não oficial de 2011/12), a zsoed2012 e as de 2016, 2020, 2021 e 2022 (sem campeonato nacional) e
a zsoed2027 (em andamento) são baixadas, mas ficam de fora da coleta (decisão do Guilherme, 24/12/2026).

Uso: python coleta/ssd-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "ssd-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesz/"
PAGINAS = ["zsoed-regchamp.html"] + [f"zsoed{a}.html" for a in range(2011, 2028)]


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "zsoedhonours.html", PASTA / "zsoedhonours.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(zsoed\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(zsoed\d+\.html)', _txt(x), re.I)) - vistas
