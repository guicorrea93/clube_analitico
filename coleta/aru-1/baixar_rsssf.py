"""Baixa as páginas da RSSSF da 1ª divisão de Aruba para data/coleta/aru-1/rsssf/: a lista de campeões
(tablesa/arubachamp.html), as páginas de temporada que ela liga (tablesa/aruba*.html) e as páginas das Antilhas
Holandesas (tablesn/nedantAA.html) para onde ela manda nos anos de 1959 a 1984, quando a página da Kopa Antiano traz a
liga de Aruba numa seção (#aruba).

Uso: python coleta/aru-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "aru-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesa/"
BASE_N = "https://www.rsssf.org/tablesn/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "arubachamp.html", PASTA / "arubachamp.html") or b"").decode("cp1252", "ignore")
    links = {p.split("#")[0] for p in re.findall(r'href="?((?:\.\./tablesn/)?(?:aruba|nedant)[a-z0-9]*\.html)', t, re.I)}
    for l in sorted(links):
        if "champ" in l:
            continue
        nome = l.split("/")[-1]
        url = BASE_N + nome if l.startswith("../") else BASE + nome
        ok = pegar(url, PASTA / nome)
        print(nome, "ok" if ok else "404", flush=True)
