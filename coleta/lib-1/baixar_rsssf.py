"""Baixa as páginas da RSSSF da liga do Líbano para data/coleta/lib-1/rsssf/: a lista de campeões (lebchamp.html) e as
páginas das temporadas que ela liga (pasta tablesl/ da RSSSF: leb34, leb63, leb75, leb88, leb90 a leb99, leb00 a leb09,
leb2010 a leb2026). A temporada de cada página sai do título dela (índice rsssf/paginas.json: {arquivo: título}).

Uso: python coleta/lib-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "lib-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesl/"


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "lebchamp.html", PASTA / "lebchamp.html")
    # só as páginas do Líbano na mesma pasta (os links "leb...html"; os de outras pastas, "../", ficam de fora)
    nomes = sorted(set(re.findall(r'href="(leb[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I)) - {"lebchamp.html"})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
