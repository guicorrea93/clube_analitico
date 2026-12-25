"""Baixa do site da FTF (tps.ftf.pf, aberto sem login) o calendário da 2ª divisão de Tahiti ("Ligue 2"), de 2015/16 a
2025/26, e as páginas do play-in, do play-down e das barragens com a 1ª divisão, para
data/coleta/tah-2/ftf/<temporada>_<competição>.html (ftf.py lê). As páginas foram baixadas na pesquisa de 22/12/2026 e
copiadas para lá; o download não repete o que já existe.

Não há página da barragem de 2017/18 nem de 2022/23 (os jogos vêm da RSSSF). 2026/27: não há mais "Ligue 2" de Tahiti
(só a "Ligue 2 Moorea", fora do escopo).

Uso: python coleta/tah-2/baixar_ftf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402
import ftf_jogos  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "tah-2" / "ftf"
BASE = "https://tps.ftf.pf/"
PAGINAS = [("2015-2016", "L2_P1_2015"), ("2016-2017", "L2_P1_2016"),   # acrescentadas em 23/12/2026
           *[(f"{a}-{a + 1}", "ligue_2") for a in range(2017, 2026)],
           ("2018-2019", "barrages_ligue_1ligue_2"), ("2020-2021", "ligue_2_play_in"), ("2020-2021", "ligue_2_play_down"),
           ("2020-2021", "barrages_ligue_1ligue_2"), ("2023-2024", "match_barrage_l1_vini_ligue_2"),
           ("2024-2025", "match_de_barrages")]


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for temp, comp in PAGINAS:
        b = pegar(f"{BASE}{temp}/{comp}", DEST / f"{temp}_{comp}.html", espera=2.0)
        print(temp, comp, "-" if b is None else len(b))
        if b is not None:   # as páginas dos jogos e o resumo dos gols (revisão de 25/12/2026)
            print("  ", *ftf_jogos.resumir(DEST / f"{temp}_{comp}.html", DEST / f"gols_{temp}_{comp}.json"), flush=True)


if __name__ == "__main__":
    main()
