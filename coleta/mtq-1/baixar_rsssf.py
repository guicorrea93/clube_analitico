"""Baixa as páginas da RSSSF da 1ª divisão de Martinica para data/coleta/mtq-1/rsssf/: a lista de campeões
(tablesm/martinchamp.html), as páginas de temporada que ela liga (tablesm/martin*.html, com a martinpre61.html dos anos
de 1919 a 1978) e as páginas dos departamentos franceses de ultramar (tablesf/frantAAAA.html) para onde ela manda de
2009/10 a 2025/26, quando a página do ano traz a liga de Martinica numa seção (#mart).

Uso: python coleta/mtq-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "mtq-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesm/"
BASE_F = "https://www.rsssf.org/tablesf/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "martinchamp.html", PASTA / "martinchamp.html") or b"").decode("cp1252", "ignore")
    links = {p.split("#")[0] for p in re.findall(r'href="?((?:\.\./tablesf/)?(?:martin|frant)[a-z0-9]*\.html)', t, re.I)}
    for l in sorted(links):
        if "champ" in l:
            continue
        nome = l.split("/")[-1]
        url = BASE_F + nome if l.startswith("../") else BASE + nome
        ok = pegar(url, PASTA / nome)
        print(nome, "ok" if ok else "404", flush=True)
