"""Baixa as páginas da RSSSF do campeonato nacional do Chade para data/coleta/cha-1/rsssf/: a lista de campeões
(tablest/tsjachamp.html; "tsja" de "Tsjaad", o nome holandês: os nomes óbvios tchadchamp, chadchamp e tsjadchamp dão 404)
e as páginas de temporada (tsja02 ... tsja09, tsja2010 ... tsja2026), que a lista e as próprias páginas ligam.

Existem (visto em 24/12/2026): tsja02, 03, 04, 05, 06, 08, 09 e tsja2010 a 2014 e 2016 a 2026; dão 404 tsja88 a tsja01,
tsja07, tsja2015 e tsja2027. A tsja2014 é a "Chad 2014/15" (a LINAFOOT 2015), a tsja2017 a "Championnat National
2016/17", a tsja2020 a "Chad 2019/20" e a tsja2026 a "Championnat National 2025/26". As páginas de 2002, 2003, 2003/04,
2010, 2011, 2012, 2021, 2024 e 2025 só têm as ligas regionais (a de N'Djaména): são baixadas, mas ficam de fora da coleta
(decisão do Guilherme, 24/12/2026).

Uso: python coleta/cha-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "cha-1" / "rsssf"
BASE = "https://www.rsssf.org/tablest/"
# a lista não liga as páginas de temporada, e algumas páginas antigas não ligam a seguinte: todas pelo nome
PAGINAS = ([f"tsja{a % 100:02d}.html" for a in range(1988, 2010)] + [f"tsja{a}.html" for a in range(2010, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "tsjachamp.html", PASTA / "tsjachamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(tsja\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(tsja\d+\.html)', _txt(x), re.I)) - vistas
