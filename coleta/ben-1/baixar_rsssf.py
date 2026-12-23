"""Baixa as páginas da RSSSF do campeonato nacional do Benin para data/coleta/ben-1/rsssf/: a lista de campeões
(tablesb/beninchamp.html) e as páginas de temporada que existem (benin82, benin96 ... benin99, benin00 ... benin08,
benin2010 ... benin2027; visto em 22/12/2026: benin83 a benin95, benin06, benin09, benin2007 a benin2009 e benin2018
dão 404). A benin00 (2000, nenhum jogo do nacional), a benin01 (2000/01, só o "Championnat Test" de Porto-Novo) e a
benin2027 (2026/27, em andamento) são baixadas, mas ficam de fora da coleta (decisão do Guilherme, 23/12/2026). As
páginas coloniais do Daomé (tablesd/dahomey49.html e dahomey58.html) também ficam de fora e não são baixadas.

Uso: python coleta/ben-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "ben-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesb/"
# a lista não liga todas as páginas de temporada: todas pelo nome (as que dão 404 ficam de fora sozinhas)
PAGINAS = (["benin82.html"] + [f"benin{a % 100:02d}.html" for a in range(1996, 2009)]
           + [f"benin{a}.html" for a in range(2010, 2028)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "beninchamp.html", PASTA / "beninchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(benin\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(benin\d+\.html)', _txt(x), re.I)) - vistas
