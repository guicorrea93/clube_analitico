"""Baixa as páginas da RSSSF do campeonato nacional de Botswana para data/coleta/bot-1/rsssf/: a lista de campeões
(tablesb/botschamp.html) e as páginas de temporada que ela liga (bots80 ... bots99, bots00 ... bots09, bots2010 ...
bots2027). A bots2027 (2026/27, em andamento) fica de fora da coleta, mas é baixada.

Uso: python coleta/bot-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "bot-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesb/"
FORA: set[str] = set()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "botschamp.html", PASTA / "botschamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(bots\d+\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
