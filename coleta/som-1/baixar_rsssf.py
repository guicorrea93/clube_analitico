"""Baixa as páginas da RSSSF do campeonato da Somália para data/coleta/som-1/rsssf/: a lista de campeões
(tabless/somachamp.html) e as páginas de temporada que existem de 2002 em diante (soma02, soma03, soma04, soma07,
soma2010 ... soma2026). De 1967 a 2001 a RSSSF não tem página de temporada (só o campeão na lista); soma05, soma06,
soma08, soma09 e soma2014 dão 404 (visto em 24/12/2026). As páginas da era colonial e da tutela da ONU (soma33 ...
soma60) ficam fora do escopo (decisão do Guilherme, 24/12/2026) e não são baixadas. A soma2023 só tem o torneio regional
e as copas (não há liga em 2023), mas é baixada para registro.

Uso: python coleta/som-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "som-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
PAGINAS = (["somachamp.html", "soma02.html", "soma03.html", "soma04.html", "soma07.html"]
           + [f"soma{a}.html" for a in range(2010, 2027) if a != 2014])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for p in PAGINAS:
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
