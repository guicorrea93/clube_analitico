"""Baixa as páginas da RSSSF da liga de Singapura para data/coleta/sgp-1/rsssf/: a lista de campeões (singchamp.html),
a história dos campeões antigos (singhist.html, as âncoras "#04" a "#64") e as páginas das temporadas que a lista liga
(pasta tabless/ da RSSSF: sing74.html ... sing99.html, sing00.html ... sing09.html, sing2010.html ... sing2026.html).
A temporada de cada página sai do título dela (índice rsssf/paginas.json: {arquivo: título}).

Uso: python coleta/sgp-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "sgp-1" / "rsssf"
BASE = "https://www.rsssf.org/tabless/"


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "singchamp.html", PASTA / "singchamp.html")
    nomes = sorted(set(re.findall(r'href="(sing[^"/#]*\.html)', lista.decode("latin-1"))) - {"singchamp.html"})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
