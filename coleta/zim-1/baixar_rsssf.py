"""Baixa as páginas da RSSSF do campeonato do Zimbábue (e da Rodésia) para data/coleta/zim-1/rsssf/: a lista de
campeões (tablesz/zimbchamp.html) e as páginas de temporada (zimb62 ... zimb99, zimb00 ... zimb09, zimb2010 ...
zimb2026), que a lista e as próprias páginas ligam. Os anos sem página (1964, 1965, 1967 a 1970, 1972, 1974, 1975, 1977,
1978, 1982, 1998 e 2022) dão 404 (visto em 23/12/2026); a de 2020 traz só a copa (a liga não foi disputada, pela
Covid-19) e fica de fora da coleta.

Uso: python coleta/zim-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "zim-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesz/"
# a lista não liga todas as páginas de temporada: todas pelo nome (as de 2010 em diante com o ano inteiro)
PAGINAS = ([f"zimb{a % 100:02d}.html" for a in range(1962, 2010)] + [f"zimb{a}.html" for a in range(2010, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "zimbchamp.html", PASTA / "zimbchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(zimb\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(zimb\d+\.html)', _txt(x), re.I)) - vistas
