"""Temporadas do campeonato sérvio (srb-1), de 1992/93 a 2025/26.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): a liga do país depois da dissolução da Iugoslávia, as 34
temporadas de 1992/93 a 2025/26: a Primeira Liga da RF Iugoslávia (1992/93 a 2001/02), a Primeira Liga da Sérvia e
Montenegro (2002/03 a 2004/05), a SuperLiga da Sérvia e Montenegro (2005/06) e a SuperLiga da Sérvia (desde 2006/07).
A Sérvia é a sucessora pela FIFA e pela UEFA; os clubes de Montenegro entram até 2005/06 (país MNE). Ficam de fora a
liga iugoslava de 1923 a 1991/92 (a competição seguinte, yug-1, como o tch-1 com o cze-1), as barragens com a 2ª
divisão e 2026/27.

A chave de cada temporada: "1992/93".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "srb-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = [_t(a) for a in range(1992, 2026)]
GRUPOS: list[str] = []
INTERROMPIDA: set = {"1998/99"}   # parada pelos bombardeios da OTAN (março de 1999), com 10 rodadas por jogar
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}
OGOL_DESDE = "1999/00"   # o ogol tem os jogos de 1999/00 e desde 2003/04 (as outras edições vêm vazias)


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ogol_competicao(t: str) -> str:
    a = ano_inicio(t)
    return "liga-jugoslava" if a <= 2001 else "liga-servia-e-montenegro" if a <= 2005 else "liga-servia"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def pais_liga(t: str) -> str:
    a = ano_inicio(t)
    return "RF Iugoslávia" if a <= 2001 else "Sérvia e Montenegro" if a <= 2005 else "Sérvia"


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    if a <= 2001:
        return "Primeira Liga da RF Iugoslávia"
    if a <= 2004:
        return "Primeira Liga da Sérvia e Montenegro"
    return "SuperLiga da Sérvia e Montenegro" if a == 2005 else "SuperLiga da Sérvia"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    yy = str(a + 1) if a == 1999 else str(a + 1)[-2:]
    if a <= 2001:
        base = "First League of FR Yugoslavia"
    elif a <= 2004:
        base = "First League of Serbia and Montenegro"
    else:
        base = "Serbia and Montenegro SuperLiga" if a == 2005 else "Serbian SuperLiga"
    return f"{a}–{yy} {base}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF, pelo ano do fim: joeg93.html ... joeg06.html (tablesj), serv07.html ...
    serv09.html, serv2010.html ... (tabless)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    if f <= 2006:
        return f"joeg{str(f)[-2:]}"
    return f"serv{str(f)[-2:]}" if f < 2010 else f"serv{f}"


def rsssf_url(t: str) -> str:
    n = rsssf_nome(t)
    return f"https://www.rsssf.org/{'tablesj' if n.startswith('joeg') else 'tabless'}/{n}.html"
