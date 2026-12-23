"""Baixa as páginas da RSSSF do campeonato nacional de Cabo Verde para data/coleta/cpv-1/rsssf/: a lista de campeões
(tablesk/kaapvchamp.html) e as páginas de temporada (kaapv76 ... kaapv99, kaapv00 ... kaapv09, kaapv2010 ...
kaapv2027). Muitas páginas antigas não existem (53, 54, 60, 61, 63, 64, 67, 68, 72 a 75, 77, 79 e 86 dão 404: antes da
independência, e em 1977, 1979 e 1986, a RSSSF só tem o campeão na lista). As páginas de 1978 (final não jogada), 1982
(não disputado), 2020 e 2021 (canceladas) e 2027 (em andamento) são baixadas, mas ficam de fora da coleta (decisão do
Guilherme, 23/12/2026).

Uso: python coleta/cpv-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "cpv-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesk/"
# a lista liga só parte das páginas de temporada: todas pelo nome (as que não existem dão 404 e ficam de fora)
PAGINAS = ([f"kaapv{a % 100:02d}.html" for a in range(1976, 2010)] + [f"kaapv{a}.html" for a in range(2010, 2028)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "kaapvchamp.html", PASTA / "kaapvchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(kaapv\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(kaapv\d+\.html)', _txt(x), re.I)) - vistas
