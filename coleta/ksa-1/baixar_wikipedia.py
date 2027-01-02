"""Baixa da Wikipédia em inglês a página da liga saudita ("Saudi Pro League": lista de campeões e vices desde 1957, como o
relatório oficial da federação de 2025) e a dos artilheiros ("List of Saudi Pro League top scorers"), para
data/coleta/ksa-1/wikipedia/: segunda fonte do campeão, do vice e do artilheiro. E as páginas da temporada na Wikipédia
em árabe (ar_<aaaa-aa>.txt, infobox "الهداف") das temporadas com artilheiro até 2005/06: a terceira fonte do artilheiro
(D-312 e D-324, 02/01/2027: as Wikipédias en e ar batem em umas temporadas e divergem em outras, 1986/87 e 2001/02).

Uso: python coleta/ksa-1/baixar_wikipedia.py
"""
from __future__ import annotations

import sys
from pathlib import Path
from urllib.parse import quote

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "ksa-1" / "wikipedia"
PAGINAS = {"en_spl": "Saudi_Pro_League", "en_artilheiros": "List_of_Saudi_Pro_League_top_scorers"}
AR = [1983, 1984, 1987, 1992, 1996, 1999, 2000, 2001, 2002, 2003, 2006]   # fim das temporadas


def titulo_ar(fim: int) -> str:
    return f"الدوري السعودي الممتاز {fim - 1}–{fim if fim == 2000 else str(fim)[2:]}"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        b = pegar(f"https://en.wikipedia.org/w/index.php?title={titulo}&action=raw", PASTA / f"{nome}.txt", espera=1.0)
        print(nome, "404" if b is None else f"{len(b)} bytes", flush=True)
    for fim in AR:
        b = pegar("https://ar.wikipedia.org/w/index.php?title=" + quote(titulo_ar(fim)) + "&action=raw",
                  PASTA / f"ar_{fim - 1}-{str(fim)[2:]}.txt", espera=1.0)
        print("ar", fim, "404" if b is None else f"{len(b)} bytes", flush=True)
