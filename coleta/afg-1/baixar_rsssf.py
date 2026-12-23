"""Baixa as páginas da RSSSF da liga do Afeganistão para data/coleta/afg-1/rsssf/: a lista de campeões (afghchamp.html)
e as páginas das temporadas que ela liga (pasta tablesa/ da RSSSF: afgh2012.html...). A temporada de cada página sai
do título dela (índice rsssf/paginas.json: {arquivo: título}). As páginas das mulheres (afgh-wom...) e dos jogos da
seleção (afgh-intres) ficam de fora.

Uso: python coleta/afg-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "afg-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesa/"
# páginas que a lista não liga, mas as de temporada ligam (em 23/12: os dados de 1969 a 2001, 2002, 2005, 2008 e 2011)
EXTRA: list[str] = ["afgh-maiwand.html", "afgh02.html", "afgh05.html", "afgh08.html", "afgh2011.html"]


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "afghchamp.html", PASTA / "afghchamp.html")
    # só as páginas do Afeganistão na mesma pasta (os links "afgh...html"; os de outras pastas, "../", ficam de fora)
    ligados = set(re.findall(r'href="(afg[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I))
    nomes = sorted((ligados | set(EXTRA)) - {"afghchamp.html"})
    nomes = [n for n in nomes if not re.match(r"afgh?-?(?:wom|intres)", n, flags=re.I)]
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], "(ligada)" if nome in ligados else "(extra)", flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
