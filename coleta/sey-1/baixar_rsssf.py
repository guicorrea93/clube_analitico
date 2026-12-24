"""Baixa as páginas da RSSSF do campeonato de Seicheles para data/coleta/sey-1/rsssf/: a lista de campeões
(tabless/seychamp.html) e as páginas de temporada que ela liga (sey88, sey90, sey94 ... sey99, sey00 ... sey09, sey2010
... sey2027) e as que as próprias páginas ligam. Os nomes seychchamp e seychelleschamp dão 404 (visto em 24/12/2026).
A sey2019 (temporada de transição sem campeão oficial) e a sey2027 (2026/27, em andamento) são baixadas, mas ficam de
fora da coleta (decisão do Guilherme, 24/12/2026).

Uso: python coleta/sey-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "sey-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
# as páginas que existem (a lista liga todas; algumas páginas antigas não ligam a seguinte): também pelo nome
PAGINAS = (["sey88.html", "sey90.html"] + [f"sey{a % 100:02d}.html" for a in range(1994, 2010)]
           + [f"sey{a}.html" for a in range(2010, 2028)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "seychamp.html", PASTA / "seychamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(sey\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(sey\d+\.html)', _txt(x), re.I)) - vistas
