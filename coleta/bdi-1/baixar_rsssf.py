"""Baixa as páginas da RSSSF do campeonato nacional do Burundi para data/coleta/bdi-1/rsssf/: a lista de campeões
(tablesb/buruchamp.html) e as páginas de temporada que ela liga (buru97 ... buru09, buru2010 ... buru2027). De 1963 a
1996 não há página de temporada. A buru2027 (a 2026/27, em andamento) é baixada, mas fica de fora da coleta (pesquisa de
23/12/2026, aprovada pelo Guilherme).

Uso: python coleta/bdi-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "bdi-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesb/"
# todas pelo nome (a lista liga as 31; algumas páginas não ligam a seguinte)
PAGINAS = ([f"buru{a % 100:02d}.html" for a in range(1997, 2010)] + [f"buru{a}.html" for a in range(2010, 2028)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "buruchamp.html", PASTA / "buruchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(buru\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(buru\d+\.html)', _txt(x), re.I)) - vistas
