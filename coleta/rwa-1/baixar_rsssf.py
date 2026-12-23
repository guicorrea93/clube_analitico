"""Baixa as páginas da RSSSF do campeonato nacional de Ruanda para data/coleta/rwa-1/rsssf/: a lista de campeões
(tablesr/rwanchamp.html; a "rwachamp" dá 404) e as páginas de temporada (rwan45 ... rwan80, rwan00 ... rwan09, rwan2010
... rwan2027), que a lista e as próprias páginas ligam. A rwan68 e a rwan70 não estão na lista: vão pelo nome. O nome
do arquivo usa o ano do fim (rwan2010 é a 2009/10). As páginas da era colonial (rwan45 a rwan59), a do "Tournoi
National" de 1968 e a da 2026/27 (em andamento) são baixadas, mas ficam de fora da coleta (decisão do Guilherme,
23/12/2026).

Uso: python coleta/rwa-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "rwa-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesr/"
# a lista liga a maior parte das páginas; as que ela não liga (rwan68, rwan70) e as de anos sem página vão pelo nome
PAGINAS = ([f"rwan{a % 100:02d}.html" for a in (1945, 1948, 1949, 1950, 1956, 1959, 1968, 1970, 1975, 1980)]
           + [f"rwan{a % 100:02d}.html" for a in range(2000, 2010)] + [f"rwan{a}.html" for a in range(2010, 2028)]
           + ["rwancuphist.html"])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "rwanchamp.html", PASTA / "rwanchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(rwan\w+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(rwan\w+\.html)', _txt(x), re.I)) - vistas
