"""Baixa as páginas da RSSSF da 1ª divisão de Saint-Martin (lado francês de São Martinho) para
data/coleta/smn-1/rsssf/: a lista de campeões (tabless/stmartinchamp.html) e as páginas de temporada que ela liga
(tabless/stmartin*.html) e as páginas das Antilhas Francesas
(tablesf/frantAAAA.html) para onde ela manda de 2009/10 em diante, com a liga de Saint-Martin numa seção (#stmstml) e a
de Saint-Barthélemy noutra (#stmstbl).

Uso: python coleta/smn-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "smn-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
BASE_F = "https://www.rsssf.org/tablesf/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "stmartinchamp.html", PASTA / "stmartinchamp.html") or b"").decode("cp1252", "ignore")
    links = {p.split("#")[0] for p in re.findall(r'href="?((?:\.\./tablesf/)?(?:stmartin|frant)[a-z0-9]*\.html)', t, re.I)}
    for l in sorted(links):
        if "champ" in l:
            continue
        nome = l.split("/")[-1]
        url = BASE_F + nome if l.startswith("../") else BASE + nome
        ok = pegar(url, PASTA / nome)
        print(nome, "ok" if ok else "404", flush=True)
