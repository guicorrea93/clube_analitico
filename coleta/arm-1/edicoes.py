"""Temporadas do campeonato armênio (arm-1), de 1992 a 2025/26.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): a liga da Armênia independente, as 35 temporadas de 1992 a
2025/26: os 34 títulos e a primavera de transição de 1995 (dois grupos de 6, sem campeão, como o 2021/22 do ukr-1).
Ficam de fora a liga da RSS da Armênia (1936 a 1991), as barragens com a 2ª divisão e 2026/27.

Ano civil de 1992 a 1995; outono-primavera em 1995/96 e 1996/97; o outono de transição de 1997; ano civil de 1998 a 2011;
a temporada longa de 2012/13 (março de 2012 a maio de 2013); outono-primavera desde 2013/14.

A chave de cada temporada: "1992" ... "1995", "1995/96", "1996/97", "1997", "1998" ... "2011", "2012/13" ... "2025/26".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "arm-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = ([str(a) for a in range(1992, 1996)] + ["1995/96", "1996/97", "1997"] + [str(a) for a in range(1998, 2012)]
              + [_t(a) for a in range(2012, 2026)])
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {"1995": "arme95", "1995/96": "arme96", "1996/97": "arme97", "1997": "arme97b"}
OGOL_DESDE = "2007"   # o ogol tem os jogos desde 2007 (as edições de 1993 a 2006 vêm vazias; 1992 não está no seletor)


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ogol_competicao(t: str) -> str:
    return "liga-armenia"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1 if "/" in t else int(t[:4])


def janela(t: str) -> tuple[str, str]:
    """Primeiro e último dia possíveis da temporada (para achar data do ogol com o ano errado)."""
    if t == "2012/13":
        return "2012-03-01", "2013-07-31"
    if "/" in t:
        return f"{ano_inicio(t)}-06-15", f"{ano_inicio(t) + 1}-07-31"
    if t == "1997":
        return "1997-07-01", "1997-12-31"
    return f"{t}-01-01", f"{t}-12-31"


def nome_oficial(t: str) -> str:
    return "Liga Premier da Armênia" if ano_inicio(t) >= 1999 else "Campeonato Armênio (Liga Superior)"


def wiki_titulo(t: str) -> str:
    if "/" in t:
        return f"{t[:4]}–{t[-2:]} Armenian Premier League"
    return f"{t} Armenian Premier League"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesa/): arme92 ... arme09 pelo ano (1995 = arme95, 1995/96 = arme96, 1996/97 =
    arme97, o outono de 1997 = arme97b); desde 2010, pelo ano do fim, com 4 dígitos (2012/13 = arme2013)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"arme{str(f)[-2:]}" if f < 2010 else f"arme{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesa/{rsssf_nome(t)}.html"
