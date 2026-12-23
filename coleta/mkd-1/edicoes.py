"""Temporadas do campeonato macedônio (mkd-1), de 1992/93 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): a Prva Liga da Macedônia independente, as 34 temporadas de
1992/93 a 2025/26 (os 33 títulos da lista de campeões da RSSSF, fyromchamp.html, mais 2019/20). 2019/20 interrompida
(covid), sem campeão, como na RSSSF ("season not finished"). Entram as fases dentro da liga (2001/02, 2014/15 e 2015/16,
com o grupo do título e o de rebaixamento) e a barragem de 1993/94 entre o 14º e o 15º da própria 1ª divisão (Borec x
Karaorman). Ficam de fora o campeonato macedônio de antes da independência (a liga da república, regional: a liga
nacional dessa época é a yug-1), as barragens com a 2ª divisão e 2026/27.

A chave de cada temporada: "1992/93".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "mkd-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = [_t(a) for a in range(1992, 2026)]
GRUPOS: list[str] = []
INTERROMPIDA: set = {"2019/20"}   # parada pela covid-19 depois da 23ª rodada (de 36); sem campeão na RSSSF
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}
OGOL_DESDE = "2005/06"   # o ogol tem os jogos desde 2005/06 (de 1997/98 a 2004/05, as edições vêm vazias)


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ogol_competicao(t: str) -> str:
    return "liga-macedonia"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    return "Prva Liga da Macedônia" if ano_inicio(t) <= 2018 else "Prva Liga da Macedônia do Norte"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    yy = str(a + 1) if a == 1999 else str(a + 1)[-2:]
    return f"{a}–{yy} Macedonian First Football League"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF, pelo ano do fim: fyrom93.html ... fyrom09.html, fyrom2010.html ... fyrom2019.html
    (tablesf) e nmkd2020.html ... nmkd2026.html (tablesn)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    if f < 2010:
        return f"fyrom{str(f)[-2:]}"
    return f"fyrom{f}" if f <= 2019 else f"nmkd{f}"


def rsssf_url(t: str) -> str:
    n = rsssf_nome(t)
    return f"https://www.rsssf.org/{'tablesn' if n.startswith('nmkd') else 'tablesf'}/{n}.html"
