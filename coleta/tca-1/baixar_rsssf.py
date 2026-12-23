"""Baixa as páginas da RSSSF da 1ª divisão de Turks e Caicos para data/coleta/tca-1/rsssf/: a lista de campeões
(turkscaicoschamp.html) e as páginas de temporada que ela liga (turkscaicos*.html).

Uso: python coleta/tca-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "tca-1" / "rsssf"
BASE = "https://www.rsssf.org/tablest/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "turkscaicoschamp.html", PASTA / "turkscaicoschamp.html") or b"").decode("cp1252", "ignore")
    paginas = {p.split("#")[0] for p in re.findall(r'href="?(turkscaicos[a-z0-9]*\.html)', t, re.I) if "champ" not in p}
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
