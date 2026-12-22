"""Baixa as páginas da RSSSF do campeonato nacional de Uganda para data/coleta/uga-1/rsssf/: a lista de campeões
(tableso/oegchamp.html, "oeg" de Oeganda), a página "Various Data 1925-1991" (oeghist.html) e as páginas de temporada
(oeg92 ... oeg99, oeg00 ... oeg09, oeg2010 ... oeg2027), que a lista e as próprias páginas ligam. A oeg2027 (2026/27, em
andamento) fica de fora da coleta, mas é baixada.

Uso: python coleta/uga-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "uga-1" / "rsssf"
BASE = "https://www.rsssf.org/tableso/"
FORA: set[str] = set()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "oegchamp.html", PASTA / "oegchamp.html") or b"").decode("cp1252", "ignore")
    # (a lista liga poucas páginas; cada página liga a anterior e a seguinte: segue os links até não haver novas)
    vistas: set[str] = set()
    fila = set(re.findall(r'href="?(oeg(?:hist|\d+)\.html)', t, re.I)) - FORA
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(oeg(?:hist|\d+)\.html)', x.decode("cp1252", "ignore"), re.I)) - vistas - FORA
