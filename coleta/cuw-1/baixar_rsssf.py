"""Baixa as páginas da RSSSF da 1ª divisão de Curaçao para data/coleta/cuw-1/rsssf/: a lista de campeões (curacaochamp.html)
e as páginas de temporada que ela liga (tablesn/nedantAA.html até 2010, quando a página traz as Antilhas Holandesas;
tablesc/curacaoAAAA.html depois).

Uso: python coleta/cuw-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "cuw-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesc/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "curacaochamp.html", PASTA / "curacaochamp.html") or b"").decode("cp1252", "ignore")
    links = {p.split("#")[0] for p in re.findall(r'href="?((?:\.\./tablesn/)?(?:nedant|curacao)[a-z0-9]*\.html)', t, re.I)}
    links |= {f"curacao{a}.html" for a in range(2011, 2027)}
    for l in sorted(links):
        if "champ" in l or "cuphist" in l:
            continue
        url = "https://www.rsssf.org/tablesn/" + l.split("/")[-1] if l.startswith("../") else BASE + l
        ok = pegar(url, PASTA / l.split("/")[-1])
        print(l.split("/")[-1], "ok" if ok else "404", flush=True)
