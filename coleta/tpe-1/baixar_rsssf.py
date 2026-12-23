"""Baixa as páginas da RSSSF da liga de Taipé Chinesa (Taiwan) para data/coleta/tpe-1/rsssf/: a lista de campeões
(taiwanchamp.html) e as páginas das temporadas que ela liga (pasta tablest/ da RSSSF). A temporada de cada página sai
do título dela (índice rsssf/paginas.json: {arquivo: título}).

Copiado de coleta/bhr-1/baixar_rsssf.py (23/12/2026); trocados a pasta (tablest/), a lista e a pasta de saída.

Uso: python coleta/tpe-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "tpe-1" / "rsssf"
BASE = "https://www.rsssf.org/tablest/"
LISTA = "taiwanchamp.html"


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + LISTA, PASTA / LISTA)
    # só as páginas de Taiwan na mesma pasta (os links "taiwan...html"; os de outras pastas, "../", ficam de fora)
    nomes = sorted(set(re.findall(r'href="(taiwan[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I)) - {LISTA})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], len(b), "bytes", flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
