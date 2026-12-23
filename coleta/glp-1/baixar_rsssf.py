"""Baixa as páginas da RSSSF da 1ª divisão de Guadalupe para data/coleta/glp-1/rsssf/: a lista de campeões
(tablesg/guadchamp.html), as páginas de temporada que ela liga (tablesg/guad*.html), as páginas dos territórios franceses
de ultramar (tablesf/frantAAAA.html, seção #guad) para onde ela manda de 2009/10 em diante e a página da liga conjunta
com a Martinica de 1996/97 (tablesm/martinguad97.html).

Uso: python coleta/glp-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "glp-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesg/"
RAIZ_RSSSF = "https://www.rsssf.org/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "guadchamp.html", PASTA / "guadchamp.html") or b"").decode("cp1252", "ignore")
    links = {p.split("#")[0] for p in re.findall(
        r'href="?((?:\.\./tables[fm]/)?(?:guad|frant|martinguad)[a-z0-9]*\.html)', t, re.I)}
    for l in sorted(links):
        if "champ" in l:
            continue
        nome = l.split("/")[-1]
        url = RAIZ_RSSSF + l[3:] if l.startswith("../") else BASE + nome
        ok = pegar(url, PASTA / nome)
        print(nome, "ok" if ok else "404", flush=True)
