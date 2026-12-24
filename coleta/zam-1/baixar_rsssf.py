"""Baixa as páginas da RSSSF do campeonato nacional da Zâmbia para data/coleta/zam-1/rsssf/: a lista de campeões
(tablesz/zambchamp.html) e as páginas de temporada que ela liga (zamb62 ... zamb99, zamb00 ... zamb09, zamb2010 ...
zamb2027). (Antes de 24/12 o arquivo baixava as páginas da Líbia, copiado do lby-1: ZAM1-028.)

Uso: python coleta/zam-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "zam-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesz/"
FORA: set[str] = set()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "zambchamp.html", PASTA / "zambchamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(zamb\d+\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
