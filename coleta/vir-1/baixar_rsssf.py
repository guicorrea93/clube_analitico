"""Baixa as páginas da RSSSF da 1ª divisão das Ilhas Virgens Americanas para data/coleta/vir-1/rsssf/: a lista de
campeões (usamaagdchamp.html), as páginas de temporada que ela liga (usamaagd*.html) e as que existem sem link
(EXTRAS: 1967/68 e 1973, só da liga de Saint Croix).

Uso: python coleta/vir-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "vir-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesu/"
EXTRAS = {"usamaagd68.html", "usamaagd73.html"}  # existem na RSSSF, mas a lista não liga

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "usamaagdchamp.html", PASTA / "usamaagdchamp.html") or b"").decode("cp1252", "ignore")
    paginas = {p.split("#")[0] for p in re.findall(r'href="?(usamaagd[a-z0-9-]*\.html)', t, re.I) if "champ" not in p}
    for p in sorted(paginas | EXTRAS):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
