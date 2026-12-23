"""Baixa as páginas da RSSSF da 1ª divisão de Sint Maarten (lado holandês de São Martinho) para
data/coleta/sxm-1/rsssf/: a lista de campeões (tabless/stmaartenchamp.html), as páginas de temporada que ela liga
(tabless/stmaarten*.html, também as ligadas só pelas próprias páginas) e, para consulta, a Division Excellence de 2011/12 e 2012/13, com clubes dos dois lados da
ilha (tablesm/martinusdexc.html), e a lista de campeões das Antilhas Holandesas (tablesn/nedantchamp.html).

Uso: python coleta/sxm-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "sxm-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"
BASE_N = "https://www.rsssf.org/tablesn/"
# stmaarten02.html existe, mas nenhuma página liga para ela (achada por sondagem em 23/12/2026; as outras
# temporadas de 1977 a 2020 sem link deram 404)
EXTRAS = {"stmaarten02.html": BASE + "stmaarten02.html",
          "martinusdexc.html": "https://www.rsssf.org/tablesm/martinusdexc.html",
          "martinuselite2023.html": "https://www.rsssf.org/tablesm/martinuselite2023.html",
          "nedantchamp.html": BASE_N + "nedantchamp.html"}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "stmaartenchamp.html", PASTA / "stmaartenchamp.html") or b"").decode("cp1252", "ignore")
    # a lista não liga todas as temporadas (2014 e 2018 só aparecem nos links "anterior/seguinte" das páginas):
    # segue também os links das páginas de temporada, até não aparecer página nova
    vistos: set[str] = set()
    fila = sorted(set(re.findall(r'href="?(stmaarten[0-9]+\.html)', t, re.I)))
    while fila:
        nome = fila.pop(0)
        if nome in vistos:
            continue
        vistos.add(nome)
        dados = pegar(BASE + nome, PASTA / nome)
        print(nome, "ok" if dados else "404", flush=True)
        if dados:
            fila += sorted(set(re.findall(r'href="?(stmaarten[0-9]+\.html)', dados.decode("cp1252", "ignore"), re.I)) - vistos)
    for nome, url in EXTRAS.items():
        ok = pegar(url, PASTA / nome)
        print(nome, "ok" if ok else "404", flush=True)
