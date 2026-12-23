"""Baixa as páginas da RSSSF da Palestina para data/coleta/ple-1/rsssf/: a lista de campeões (paleschamp.html) e
as páginas das temporadas que ela liga (pasta tablesp/ da RSSSF: pales45.html, pales86.html, pales2013.html...). Cada
página de temporada traz várias competições em âncoras (#prof: liga da Cisjordânia; #gaza: liga de Gaza; #arafat,
#wbc, #gazacup, #sup: copas). A temporada de cada página sai do título dela (índice rsssf/paginas.json:
{arquivo: título}). A página do ano em andamento que a lista ainda não liga entra por EXTRA (404 é aceito).

Uso: python coleta/ple-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "ple-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesp/"
# páginas que a lista (atualizada em 12/10/2024) não liga: as temporadas seguintes, se existirem, e a lista das datas
# de fundação dos clubes (palesfound.html, ligada pelas páginas das temporadas; ajuda na identidade dos clubes)
EXTRA: list[str] = ["pales2025.html", "pales2026.html", "palesfound.html"]


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "paleschamp.html", PASTA / "paleschamp.html")
    # só as páginas da Palestina na mesma pasta (os links "pales...html"; os de outras pastas, "../", ficam de fora)
    ligados = set(re.findall(r'href="(pales[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I))
    nomes = sorted((ligados | set(EXTRA)) - {"paleschamp.html"})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], "(ligada)" if nome in ligados else "(extra)", flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
