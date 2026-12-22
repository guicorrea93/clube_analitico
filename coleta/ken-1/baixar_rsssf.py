"""Baixa as páginas da RSSSF do campeonato nacional do Quênia para data/coleta/ken-1/rsssf/: a lista de campeões
(tablesk/kenyachamp.html) e as páginas de temporada que ela liga (kenya61 ... kenya99, kenya00 ... kenya09, kenya2010 ...
kenya2027). A kenya2027 (2026/27, em andamento) fica de fora da coleta, mas é baixada.

Uso: python coleta/ken-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "ken-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesk/"
FORA: set[str] = set()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "kenyachamp.html", PASTA / "kenyachamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(kenya\d+\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
