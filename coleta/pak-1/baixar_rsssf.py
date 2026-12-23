"""Baixa as páginas da RSSSF da liga do Paquistão para data/coleta/pak-1/rsssf/: a lista de campeões (pakichamp.html)
e as páginas das temporadas que ela liga (pasta tablesp/ da RSSSF: paki2010.html...). A temporada de cada página sai do
título dela (índice rsssf/paginas.json: {arquivo: título}). As páginas das mulheres (paki-wom...) e dos jogos da
seleção (paki-intres) ficam de fora.

Uso: python coleta/pak-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "pak-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesp/"
# páginas que a lista não liga: as que as setas "anterior/seguinte" das temporadas citam (e 2024 a 2026, por garantia)
EXTRA: list[str] = ["paki02.html", "paki72.html", "paki96.html", "paki2016.html", "paki2017.html", "paki2019.html",
                    "paki2021.html", "paki2023.html", "paki2024.html", "paki2025.html", "paki2026.html", "paki2-05.html",
                    "paki3-07.html"]


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "pakichamp.html", PASTA / "pakichamp.html")
    # só as páginas do Paquistão na mesma pasta (os links "paki...html"; os de outras pastas, "../", ficam de fora)
    ligados = set(re.findall(r'href="(paki[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I))
    nomes = sorted((ligados | set(EXTRA)) - {"pakichamp.html"})
    nomes = [n for n in nomes if not re.match(r"paki-?(?:wom|intres)", n, flags=re.I)]
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], "(ligada)" if nome in ligados else "(extra)", flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
