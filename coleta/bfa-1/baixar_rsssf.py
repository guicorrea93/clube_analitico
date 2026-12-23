"""Baixa as páginas da RSSSF do campeonato nacional de Burkina Faso para data/coleta/bfa-1/rsssf/: a lista de campeões
(tablesb/burkfchamp.html) e as páginas de temporada que ela liga (burkf61, burkf64, burkf84, burkf89 ... burkf99,
burkfcup95, burkf00 ... burkf09, burkf2010 ... burkf2027) e as que elas ligam (burkf57, a era colonial). A burkf57 (os
torneios regionais de 1956/57) e a burkf2027 (a 2026/27, em andamento) são baixadas, mas ficam de fora da coleta
(decisão do Guilherme, 23/12/2026).

Uso: python coleta/bfa-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "bfa-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesb/"
# as páginas que a lista liga (vistas em 22/12/2026); as outras vêm pelos links das próprias páginas
PAGINAS = (["burkf61.html", "burkf64.html", "burkf84.html", "burkfcup95.html"]
           + [f"burkf{a % 100:02d}.html" for a in list(range(1989, 1995)) + [1996, 1997, 1998, 1999]]
           + [f"burkf{a % 100:02d}.html" for a in range(2000, 2010)] + [f"burkf{a}.html" for a in range(2010, 2028)])
_LINK = r'href="?(burkf(?:cup)?\d+\.html)'


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "burkfchamp.html", PASTA / "burkfchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(_LINK, t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(_LINK, _txt(x), re.I)) - vistas
