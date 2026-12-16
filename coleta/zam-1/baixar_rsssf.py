"""Baixa as páginas da RSSSF do campeonato nacional da Líbia para data/coleta/zam-1/rsssf/: a lista de campeões
(tablesl/libchamp.html) e as páginas de temporada que ela liga (lib64 ... lib99, lib00 ... lib09, lib2010 ... lib2026).
As páginas da era colonial e do pós-guerra (libkoloniehist, libpostww2) ficam fora.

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
BASE = "https://www.rsssf.org/tablesl/"
FORA: set[str] = set()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "libchamp.html", PASTA / "libchamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(lib\d+\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
