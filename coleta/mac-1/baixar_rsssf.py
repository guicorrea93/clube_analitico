"""Baixa as páginas da RSSSF da liga de Macau para data/coleta/mac-1/rsssf/: a lista de campeões (macaochamp.html) e
as páginas das temporadas que ela liga (pasta tablesm/ da RSSSF; os links "macao...html"). A temporada de cada página
sai do título dela (índice rsssf/paginas.json: {arquivo: título}).

Uso: python coleta/mac-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "mac-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesm/"
# páginas de temporada que a lista não liga (23/12: a de 2020, a liga em turno único de set-nov 2020, que a lista dá
# como "2019/20 not held"; procuradas e sem página: 1949, 1950, 1962, 1963, 1973, 1985 a 1999, 2009)
EXTRA: list[str] = ["macao2020.html"]


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "macaochamp.html", PASTA / "macaochamp.html")
    # só as páginas de Macau na mesma pasta (os links "macao...html"; os de outras pastas, "../", ficam de fora)
    ligados = set(re.findall(r'href="(macao[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I))
    nomes = sorted((ligados | set(EXTRA)) - {"macaochamp.html"})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], "(ligada)" if nome in ligados else "(extra)", flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
