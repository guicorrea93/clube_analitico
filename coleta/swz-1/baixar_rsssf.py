"""Baixa as páginas da RSSSF do campeonato de Essuatíni (ex-Suazilândia) para data/coleta/swz-1/rsssf/: a lista de
campeões (tabless/swazchamp.html) e as páginas de temporada que existem (swaz71, swaz72, swaz76, swaz92, swazcup93,
swaz94 a swaz97, swaz99, swaz00 a swaz09, swaz2010 a swaz2026). A swaz70 (1969/70, "no information available"), a swaz83
(só as copas) e a swaz2027 (2026/27, em andamento) são baixadas para consulta, mas ficam de fora da coleta (escopo
aprovado pelo Guilherme em 23/12/2026). Não existem (404, visto em 22/12/2026): swaz73 a swaz75, swaz77 a swaz82,
swaz84 a swaz91, swaz93 e swaz98.

Uso: python coleta/swz-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "swz-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
# as páginas pelo nome (a lista liga as de temporada; algumas antigas não ligam a seguinte)
PAGINAS = (["swaz70.html", "swaz71.html", "swaz72.html", "swaz76.html", "swaz83.html", "swaz92.html", "swazcup93.html"]
           + [f"swaz{a % 100:02d}.html" for a in (1994, 1995, 1996, 1997, 1999)]
           + [f"swaz{a % 100:02d}.html" for a in range(2000, 2010)] + [f"swaz{a}.html" for a in range(2010, 2028)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "swazchamp.html", PASTA / "swazchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(swaz(?:cup)?\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(swaz(?:cup)?\d+\.html)', _txt(x), re.I)) - vistas
