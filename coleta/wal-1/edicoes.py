"""Temporadas do campeonato galês (wal-1), de 1992/93 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 34 títulos "League of Wales" da lista da RSSSF
(tablesw/walchamp.html), de 1992/93 a 2025/26. Cada edição com todas as fases da liga: turno e returno até 2009/10; desde
2010/11 a fase regular, a fase do título e a do rebaixamento (com os pontos acumulados). Ficam de fora os play-offs de
vaga europeia (como no mlt-1), as barragens e promoções com a 2ª divisão, as ligas regionais de antes de 1992 e 2026/27.
2019/20 foi interrompida pela covid (classificação por média de pontos, Connah's Quay campeão). As temporadas sem
nenhuma data nas fontes (1992/93, 1994/95, 1996/97 e 1997/98) entram só com o placar da matriz da Wikipédia.

A chave de cada temporada: "1992/93" (outono-primavera, em todas).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "wal-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = [_t(a) for a in range(1992, 2026)]
# 2019/20: suspensa pela covid depois de 4 rodadas do split e abandonada em 19/05/2020 (RSSSF, wal2020.html)
INTERROMPIDA: set = {"2019/20"}
SPLIT_DESDE = "2010/11"   # (12 clubes: 22 rodadas e o split em 6 + 6, com os pontos acumulados)
OGOL_COMPETICAO = "liga-pais-de-gales/248"
PROXIMA = "2026/27"
# a página da competição no ogol não tem o seletor de edições (ogol.edicoes): os ids, pelos links dela (as edições de
# 1994/95 a 1998/99 vêm vazias; a de 1992/93 tem os jogos sem data)
OGOL_ID: dict[str, str] = {
    **{_t(a): str(26420 - (a - 1992)) for a in range(1992, 2007)},
    "2007/08": "2069", "2008/09": "2282", "2009/10": "8718", "2010/11": "15292", "2011/12": "23826",
    "2012/13": "47538", "2013/14": "58937", "2014/15": "69967", "2015/16": "87192", "2016/17": "98145",
    "2017/18": "112758", "2018/19": "125125", "2019/20": "136034", "2020/21": "147494", "2021/22": "156280",
    "2022/23": "165990", "2023/24": "175752", "2024/25": "187501", "2025/26": "213892", "2026/27": "220098",
}
# as edições do ogol com os jogos datados (1992/93: os 380 jogos sem data e com as rodadas R1 a R40 numa liga de 38
# rodadas; 1994/95 a 1998/99: vazias)
OGOL_USAR = {"1993/94"} | {_t(a) for a in range(1999, 2027)}


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    """League of Wales até 2001/02, Welsh Premier League de 2002/03 a 2018/19 e Cymru Premier desde 2019/20 (RSSSF e
    Wikipédia)."""
    a = ano_inicio(t)
    return "League of Wales" if a < 2002 else "Welsh Premier League" if a < 2019 else "Cymru Premier"


def wiki_titulo(t: str) -> str:
    """"1992–93 League of Wales" até 2001/02 ("1999–2000"), "2002–03 Welsh Premier League" até 2018/19 e
    "2019–20 Cymru Premier" desde então (os títulos dos artigos mudam com o nome da liga)."""
    a = ano_inicio(t)
    yy = str(a + 1) if a == 1999 else str(a + 1)[-2:]
    return f"{a}–{yy} {nome_oficial(t)}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesw), pelo ano do FIM: wal93 (1992/93) ... wal99, wal00 (1999/2000) ... wal09
    (2008/09), wal2010 (2009/10) ... wal2026 (2025/26)."""
    f = ano_fim(t)
    return f"wal{str(f)[-2:]}" if f < 2010 else f"wal{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesw/{rsssf_nome(t)}.html"
