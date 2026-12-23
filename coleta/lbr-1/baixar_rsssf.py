"""Baixa as páginas da RSSSF do campeonato nacional da Libéria para data/coleta/lbr-1/rsssf/: a lista de campeões
(tablesl/liberchamp.html) e as páginas de temporada que a lista e as próprias páginas ligam (liber56, liber69 ... liber99,
liber00 ... liber09, liber2010 ... liber2027) e a libercup98 (a copa de 1997/98, que dá o campeão da liga de 1998).
A liber56 (1956/57, campeão desconhecido) e a liber2027 (2026/27, em andamento) são baixadas, mas ficam de fora da coleta
(decisão do Guilherme, 23/12/2026). Os outros nomes (liber63, 67, 72, 76, 78, 80, 81, 83, 85, 87, 88, 91, 95, 97, 98,
01, liber2011 ...) deram 404 na pesquisa de 23/12/2026.

Uso: python coleta/lbr-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "lbr-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesl/"
_RX = r'href="?(liber(?:cup)?\d+\.html)'


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "liberchamp.html", PASTA / "liberchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(re.findall(_RX, t, re.I)) | {"libercup98.html"}
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(_RX, _txt(x), re.I)) - vistas
