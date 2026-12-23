"""Baixa as páginas da RSSSF da liga indonésia para data/coleta/idn-1/rsssf/: as listas de campeões (indochamp.html, os
(semi)profissionais desde 1979, e indoamchamp.html, a Perserikatan amadora de 1951 a 1994) e as páginas das temporadas
que elas ligam (pasta tablesi/ da RSSSF). A temporada de cada página sai do título dela (índice rsssf/paginas.json:
{arquivo: título}). Uma página pode ter mais de uma competição (âncoras #gal, #per, #isl, #lpi, #tsc, #liga1).

Uso: python coleta/idn-1/baixar_rsssf.py
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "idn-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesi/"
LISTAS = ["indochamp.html", "indoamchamp.html"]
FORA = {"indosoeharto.html", "indoamclubchamp.html"}


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    # a lista dos (semi)profissionais (Galatama, Liga Indonesia, LSI, Liga 1, e a LPI rebelde) e a dos amadores
    # (Perserikatan, 1951-1994); as páginas das temporadas são as da própria pasta tablesi/ que começam por "indo"
    # (o link pode ter âncora: "indo2011.html#isl"); a copa Soeharto e o campeonato amador de clubes ficam de fora
    listas = [pegar(BASE + n, PASTA / n) for n in LISTAS]
    nomes = set()
    for lista in listas:
        nomes |= set(re.findall(r'href="(indo[^"/#]*\.html)(?:#[^"]*)?"', lista.decode("latin-1"), flags=re.I))
    nomes = sorted(nomes - set(LISTAS) - FORA)
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
