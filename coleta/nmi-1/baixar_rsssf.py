"""Baixa as páginas da RSSSF da liga das Ilhas Marianas do Norte para data/coleta/nmi-1/rsssf/: a lista de campeões
(nmarianaschamp.html) e as páginas das temporadas que ela liga (pasta tablesn/ da RSSSF: "nmarianas05.html",
"nmarianas2010.html", "nmi2017.html"). A temporada de cada página sai do título dela (índice rsssf/paginas.json:
{arquivo: título}).

As páginas femininas ("nmi-wom...", "nmi-womchamp.html") ficam de fora. A lista de campeões nem sempre liga todas as
páginas: EXTRA traz as que a busca achou e que ela não liga (o script tenta todas; 404 fica no log).

Uso: python coleta/nmi-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "nmi-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesn/"
# páginas por temporada com os nomes dos dois padrões da RSSSF (antigo "nmarianasAA", novo "nmiAAAA")
EXTRA = ([f"nmarianas{a % 100:02d}.html" for a in range(2005, 2010)] + ["nmarianas07b.html"]
         + [f"nmarianas{a}.html" for a in range(2010, 2017)] + [f"nmi{a}.html" for a in range(2010, 2027)])


def texto(b: bytes) -> str:
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = pegar(BASE + "nmarianaschamp.html", PASTA / "nmarianaschamp.html")
    # só as páginas masculinas na mesma pasta (os links "nmarianas..." e "nmi..."); as femininas ficam de fora
    ligadas = set(re.findall(r'href="((?:nmarianas|nmi)[^"/#]*\.html)', lista.decode("latin-1"), flags=re.I))
    nomes = sorted({n for n in ligadas | set(EXTRA) if "wom" not in n.lower()} - {"nmarianaschamp.html"})
    indice = {}
    for nome in nomes:
        b = pegar(BASE + nome, PASTA / nome, espera=1.0)
        if b:
            indice[nome] = next((l.strip() for l in texto(b).split("\n") if l.strip()), "")
            print(nome, "ligada" if nome in ligadas else "extra", indice[nome], flush=True)
        else:
            print(nome, "404", flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
