"""Baixa as páginas da RSSSF da liga do Nepal para data/coleta/nep-1/rsssf/: a lista de campeões (nepalchamp.html) e
as páginas das temporadas que ela liga (pasta tablesn/ da RSSSF: nepal2013.html...). A temporada de cada página sai do
título dela (índice rsssf/paginas.json: {arquivo: título}). As páginas das mulheres (nepal-wom...) e dos jogos da
seleção (nepal-intres) ficam de fora.

Uso: python coleta/nep-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "nep-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesn/"
# páginas de temporada que a lista não liga (preenchido depois de ver a lista, se faltar alguma)
EXTRA: list[str] = ["nepalfound.html"]   # a lista de datas de fundação dos clubes (identidade)


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "nepalchamp.html", PASTA / "nepalchamp.html")
    # só as páginas do Nepal na mesma pasta (os links "nepal...html"; os de outras pastas, "../", ficam de fora)
    ligados = set(re.findall(r'href="(nepal[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I))
    nomes = sorted((ligados | set(EXTRA)) - {"nepalchamp.html"})
    nomes = [n for n in nomes if not re.match(r"nepal-?(?:wom|intres)", n, flags=re.I)]
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, indice[nome], "(ligada)" if nome in ligados else "(extra)", flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
