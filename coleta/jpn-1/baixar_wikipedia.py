"""Baixa da Wikipédia em inglês as listas de campeões japoneses ("List of Japanese football champions", com a JSL e a
J1, e "J1 League") para data/coleta/jpn-1/wikipedia/, segunda fonte do campeão e do vice.

D-324 (02/01/2027), artilheiros: da Wikipédia em japonês, "日本サッカーリーグ" (ja_jsl.txt, seção 個人賞: o 得点王 de cada
temporada da JSL) e "Jリーグアウォーズ" (ja_awards.txt: o 得点王 de cada ano da J1); da em inglês, "Frank Ordenewitz"
(en_Frank_Ordenewitz.txt: o apelido "Otze" e os 7 gols de 1993 e os 30 de 1994 no JEF United Ichihara).

Uso: python coleta/jpn-1/baixar_wikipedia.py
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "jpn-1" / "wikipedia"
PAGINAS = {"en_campeoes": "List_of_Japanese_football_champions", "en_j1": "J1_League",
           "en_jsl": "Japan_Soccer_League", "en_Frank_Ordenewitz": "Frank_Ordenewitz",
           "ja_jsl": "日本サッカーリーグ", "ja_awards": "Jリーグアウォーズ"}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        url = f"https://{nome[:2]}.wikipedia.org/w/index.php?title={urllib.parse.quote(titulo)}&action=raw"
        b = pegar(url, PASTA / f"{nome}.txt", espera=1.0)
        print(nome, "404" if b is None else f"{len(b)} bytes", flush=True)
