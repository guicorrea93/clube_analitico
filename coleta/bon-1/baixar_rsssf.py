"""Baixa as páginas da RSSSF da 1ª divisão de Bonaire para data/coleta/bon-1/rsssf/: a lista de campeões
(tablesb/bonairechamp.html), as páginas de temporada que ela liga (tablesb/bonaireAAAA.html, de 2013 em diante), as páginas
das Antilhas Holandesas (tablesn/nedantAA.html, com a liga de Bonaire numa seção #bonaire/#bon em vários anos de 1960 a
2010) e as de Aruba que ela liga (tablesa/aruba67.html e aruba68.html, com uma seção #bonaire).

Também baixa a lista das Antilhas (tablesn/nedantchamp.html) e as páginas de temporada que ela liga de 1960 em diante, porque
algumas trazem a seção de Bonaire sem que a lista de Bonaire as ligue; e tenta bonaireAAAA.html de 2011 a 2027, fora da
lista.

Uso: python coleta/bon-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "bon-1" / "rsssf"
SITE = "https://www.rsssf.org/"
BASE = SITE + "tablesb/"
RX = r'href="?((?:\.\./tables[an]/)?(?:bonaire|nedant|aruba)[a-z0-9]*\.html)'


def url_de(l: str, base: str) -> str:
    return SITE + l[3:] if l.startswith("../") else base + l


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "bonairechamp.html", PASTA / "bonairechamp.html") or b"").decode("cp1252", "ignore")
    urls = {url_de(p.split("#")[0], BASE) for p in re.findall(RX, t, re.I)}
    urls |= {f"{BASE}bonaire{a}.html" for a in range(2011, 2028)}
    tn = (pegar(SITE + "tablesn/nedantchamp.html", PASTA / "nedantchamp.html") or b"").decode("cp1252", "ignore")
    for p in re.findall(r'href="?(nedant(\d+)[a-z]?\.html)', tn, re.I):
        aa = p[1]
        if len(aa) == 4 or aa[0] in "6789" or aa[0] == "0":
            urls.add(SITE + "tablesn/" + p[0])
    for u in sorted(urls):
        nome = u.rsplit("/", 1)[-1]
        if "champ" in nome:
            continue
        ok = pegar(u, PASTA / nome)
        print(nome, "ok" if ok else "404", flush=True)
