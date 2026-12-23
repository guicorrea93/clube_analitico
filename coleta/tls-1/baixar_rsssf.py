"""Baixa as páginas da RSSSF da liga de Timor-Leste para data/coleta/tls-1/rsssf/: a lista de campeões
(oosttimchamp.html) e as páginas das temporadas que ela liga (pasta tableso/ da RSSSF: oosttim73.html,
oosttim2016.html...). A temporada de cada página sai do título dela (índice rsssf/paginas.json: {arquivo: título}).
A página da copa (oosttimcuphist.html) fica de fora.

Uso: python coleta/tls-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "tls-1" / "rsssf"
BASE = "https://www.rsssf.org/tableso/"
# páginas de temporada que a lista não liga (em 23/12: 2010 e 2011, Taça Digicel; 2015, só copa; 2020 e 2024, Copa
# FFTL). A 2021 é a oosttim2022.html (título "East Timor 2021"); a oosttim2021.html dá 404.
EXTRA: list[str] = ["oosttim2010.html", "oosttim2011.html", "oosttim2015.html", "oosttim2020.html",
                    "oosttim2021.html", "oosttim2024.html"]


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "oosttimchamp.html", PASTA / "oosttimchamp.html")
    # só as páginas de Timor na mesma pasta (os links "oosttim...html"; os de outras pastas, "../", ficam de fora)
    ligados = set(re.findall(r'href="(oosttim[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I))
    nomes = sorted((ligados | set(EXTRA)) - {"oosttimchamp.html", "oosttimcuphist.html"})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], "(ligada)" if nome in ligados else "(extra)", flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
