"""Baixa as páginas da RSSSF da 1ª divisão da Guiana Francesa para data/coleta/guf-1/rsssf/: a lista de campeões
(tablesf/frguychamp.html) e as páginas de temporada que ela liga (tablesf/frguy*.html; ficam de fora a lista da 2ª
divisão, a lista da copa e as páginas do futebol feminino), mais as páginas que existem mas a lista não liga (EXTRAS:
frguy73.html, de 1972/73, achada por busca; sondados em 23/12 sem página: 1937-1972 e 1974-1996 salvo as ligadas, e 2026).

Uso: python coleta/guf-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "guf-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesf/"
EXTRAS = ["frguy73.html"]

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "frguychamp.html", PASTA / "frguychamp.html") or b"").decode("cp1252", "ignore")
    links = {p.split("#")[0] for p in re.findall(r'href="?(frguy[a-z0-9]*\.html)', t, re.I)}
    for l in sorted(links | set(EXTRAS)):
        if "champ" in l or "cup" in l or "wom" in l:
            continue
        ok = pegar(BASE + l, PASTA / l)
        print(l, "ok" if ok else "404", flush=True)
