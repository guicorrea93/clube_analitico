"""Baixa do site da FTF (tps.ftf.pf, aberto sem login) a página de cada temporada da copa, de 2016/17 a 2024/25, para
data/coleta/tah-copa/ftf/<temporada>.html. A página traz o calendário: cada jogo com data (dia/mês), estádio, times e
placar. Serve para conferir os jogos da RSSSF e completar data e estádio. 2025/26: o endereço da copa não foi achado.

Uso: python coleta/tah-copa/baixar_ftf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402
import ftf_jogos  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "tah-copa" / "ftf"
BASE = "https://tps.ftf.pf/"
# temporada da FTF -> nome da copa no endereço
SLUGS = {"2016-2017": "coupe_tahiti_nui_", "2017-2018": "coupe_tahiti_nui", "2018-2019": "coupe_tahiti_nui_h",
         **{f"{a}-{a + 1}": "coupe_de_polynesie" for a in range(2019, 2025)}}


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for temp, slug in SLUGS.items():
        b = pegar(f"{BASE}{temp}/{slug}", DEST / f"{temp}.html", espera=2.0)
        print(temp, "-" if b is None else len(b))
        if b is not None:   # as páginas dos jogos e o resumo dos gols (revisão de 25/12/2026)
            print("  ", *ftf_jogos.resumir(DEST / f"{temp}.html", DEST / f"gols_{temp}.json"), flush=True)


if __name__ == "__main__":
    main()
