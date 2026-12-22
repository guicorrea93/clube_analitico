"""Baixa as páginas da RSSSF da liga vietnamita para data/coleta/vie-1/rsssf/: a lista de campeões (vietchamp.html) e as
páginas das temporadas que ela liga (pasta tablesv/ da RSSSF). A temporada de cada página sai do título dela (índice
rsssf/paginas.json: {arquivo: título}).

Uso: python coleta/vie-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "vie-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesv/"


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "vietchamp.html", PASTA / "vietchamp.html")
    nomes = sorted(set(re.findall(r'href="(viet[^"/]*\.html)"', lista.decode("latin-1"))) - {"vietchamp.html"})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
