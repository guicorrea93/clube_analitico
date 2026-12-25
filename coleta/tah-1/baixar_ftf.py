"""Baixa do site da FTF (tps.ftf.pf, aberto sem login) o calendário da 1ª divisão do Taiti ("Ligue 1"), de 2015/16 a
2024/25, para data/coleta/tah-1/ftf/<temporada>_<competição>.html, e as páginas dos jogos (para o cache, ftf_jogos.py), com o
resumo dos gols em data/coleta/tah-1/ftf/gols_<temporada>_<competição>.json (revisão de 25/12/2026: os autores dos gols da
FTF, liberados pelo Guilherme). 2025/26: o endereço não foi achado. Os nomes das páginas foram achados em 25/12/2026
(2022/23 e 2023/24 só com a 1ª fase, 66 jogos).

Uso: python coleta/tah-1/baixar_ftf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402
import ftf_jogos  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "tah-1" / "ftf"
BASE = "https://tps.ftf.pf/"
PAGINAS = [("2015-2016", "L1_P1_2015"), ("2016-2017", "L1_P1_2016"), ("2017-2018", "ligue_1_vini"),
           ("2018-2019", "ligue_1_vini"), ("2019-2020", "ligue_1_vini_"), ("2020-2021", "ligue_1_vini_"),
           ("2021-2022", "ligue_1_vini"), ("2022-2023", "ligue_1_vini"), ("2023-2024", "ligue_1_vini"),
           ("2024-2025", "ligue_1_vini")]


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    DEST.mkdir(parents=True, exist_ok=True)
    for temp, comp in PAGINAS:
        arq = DEST / f"{temp}_{comp}.html"
        b = pegar(f"{BASE}{temp}/{comp}", arq, espera=2.0)
        if b is None:
            print(temp, comp, "-")
            continue
        n, c = ftf_jogos.resumir(arq, DEST / f"gols_{temp}_{comp}.json")
        print(temp, comp, n, "jogos;", c, "com os gols", flush=True)


if __name__ == "__main__":
    main()
