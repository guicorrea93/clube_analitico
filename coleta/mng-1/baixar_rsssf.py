"""Baixa as páginas da RSSSF da liga da Mongólia para data/coleta/mng-1/rsssf/: a lista de campeões (mongchamp.html) e
as páginas das temporadas que ela liga (pasta tablesm/ da RSSSF; os links "mong...html"). A temporada de cada página
sai do título dela (índice rsssf/paginas.json: {arquivo: título}).

Uso: python coleta/mng-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "mng-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesm/"


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "mongchamp.html", PASTA / "mongchamp.html")
    # só as páginas da Mongólia na mesma pasta (os links "mong...html"; os de outras pastas, "../", ficam de fora)
    nomes = sorted(set(re.findall(r'href="(mong[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I)) - {"mongchamp.html"})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
