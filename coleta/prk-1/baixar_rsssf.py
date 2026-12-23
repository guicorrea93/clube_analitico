"""Baixa as páginas da RSSSF da liga da Coreia do Norte para data/coleta/prk-1/rsssf/: a lista de campeões
(nkorchamp.html) e as páginas das temporadas que ela liga (pasta tablesn/ da RSSSF). A temporada de cada página sai do
título dela (índice rsssf/paginas.json: {arquivo: título}).

Uso: python coleta/prk-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "prk-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesn/"
LISTA = "nkorchamp.html"
# nomes que nenhuma página liga, tentados à parte (a Wikipédia cita nkor2011.html; os outros anos, por via das dúvidas)
EXTRA = {f"nkor{a:02d}.html" for a in (97, 98, 99, 0, 1, 3, 5, 8)} | {f"nkor{a}.html" for a in (2010, 2011, 2012, 2017, 2021)}


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + LISTA, PASTA / LISTA)
    # só as páginas da Coreia do Norte na mesma pasta (os links "nkor...html"; os de outras pastas, "../", ficam de fora).
    # A lista não liga todas: 2005, 2008, 2010 e 2012 só aparecem nos links "anterior/seguinte" das outras páginas, então
    # os links de cada página baixada também são seguidos; e tenta os nomes que nenhuma página liga (EXTRA; 404 = não há)
    # (as páginas da liga feminina, "nkor-wom...", ficam de fora; a "nkorfound.html", datas de fundação, ajuda na
    # identidade dos clubes)
    links = lambda b: {x for x in re.findall(r'href="(nkor[^"/#]*\.html)', b.decode("latin-1"), flags=re.I) if "wom" not in x}
    fila = sorted(links(lista) | EXTRA)
    vistos, indice = {LISTA}, {}
    while fila:
        nome = fila.pop(0)
        if nome in vistos:
            continue
        vistos.add(nome)
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], flush=True)
            fila += sorted(links(b) - vistos)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
