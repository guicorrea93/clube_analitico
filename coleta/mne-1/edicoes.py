"""Temporadas do campeonato montenegrino (mne-1), de 2006/07 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): a Prva CFL de Montenegro independente, os 20 títulos "since
independence" da lista de campeões da RSSSF (tablesm/montegchamp.html), todos com jogos: o calendário do ogol, conferido
com a matriz da Wikipédia (en) e com as rodadas da RSSSF (18 temporadas; em 2011/12 e 2025/26 ela só tem a tabela).
2019/20 interrompida (covid) depois da 31ª rodada (de 36), com o Budućnost campeão pela tabela do abandono. Ficam de fora
as ligas regionais e da república na Iugoslávia (1922-1940 e 1946-2005/06), a fase na Sérvia e Montenegro (no srb-1), as
barragens com a 2ª divisão e 2026/27.

A chave de cada temporada: "2006/07".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "mne-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = [_t(a) for a in range(2006, 2026)]
GRUPOS: list[str] = []
INTERROMPIDA: set = {"2019/20"}   # abandonada pela covid-19 depois da 31ª rodada (de 36); a tabela valeu como final
# a edição do ogol pelo id ("liga-montenegrina", competição 198)
OGOL_ID: dict[str, str] = {
    "2006/07": "1461", "2007/08": "1593", "2008/09": "5131", "2009/10": "8635", "2010/11": "15297",
    "2011/12": "23625", "2012/13": "47415", "2013/14": "58470", "2014/15": "70142", "2015/16": "87202",
    "2016/17": "98125", "2017/18": "107526", "2018/19": "125126", "2019/20": "135608", "2020/21": "146970",
    "2021/22": "156101", "2022/23": "165620", "2023/24": "175709", "2024/25": "187705", "2025/26": "202596",
    "2026/27": "219645",
}
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}
OGOL_DESDE = "2006/07"   # o ogol tem os jogos desde a 1ª edição


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ogol_competicao(t: str) -> str:
    return "liga-montenegrina"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    return "Prva crnogorska fudbalska liga"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    return f"{a}–{str(a + 1)[-2:]} Montenegrin First League"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesm/), pelo ano do fim: monteg07, monteg08 e monteg09 (2006/07 a 2008/09) e,
    desde 2009/10, com 4 dígitos (monteg2010 ... monteg2026)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"monteg{str(f)[-2:]}" if f < 2010 else f"monteg{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesm/{rsssf_nome(t)}.html"
