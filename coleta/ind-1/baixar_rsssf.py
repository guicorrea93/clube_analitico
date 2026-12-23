"""Baixa as páginas da RSSSF da liga da Índia para data/coleta/ind-1/rsssf/: a lista de campeões (indiachamp.html) e as
páginas das temporadas que ela liga (pasta tablesi/ da RSSSF: india97.html ... india09.html, india2010.html ...
india2026.html). Cada página tem a NFL/I-League ("#nfl1") e, de 2015 em diante, a ISL ("#circus"). A temporada de cada
página sai do título dela (índice rsssf/paginas.json: {arquivo: título}); a ISL de 2014 está na india2015.html (a
temporada 2014/15), a de 2015 na india2016.html e assim por diante (edicoes.EDICOES).

Uso: python coleta/ind-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "ind-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesi/"
# páginas que a lista não liga (nenhuma: as 30 temporadas, de 1996/97 a 2025/26, estão na lista)
EXTRA: list[str] = []


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "indiachamp.html", PASTA / "indiachamp.html")
    # só as páginas da Índia na mesma pasta (os links "india...html"; os de outras pastas, "../", ficam de fora)
    nomes = sorted(set(re.findall(r'href="(india[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I))
                   - {"indiachamp.html"} | set(EXTRA))
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
