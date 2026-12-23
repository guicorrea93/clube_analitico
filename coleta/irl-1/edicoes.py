"""Temporadas do campeonato irlandês (irl-1), de 1921/22 a 2026.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): a liga da República da Irlanda inteira, os 106 títulos da lista
da RSSSF (ierchamp.html): a League of Ireland em divisão única (1921/22 a 1984/85), a Premier Division de inverno (1985/86
a 2001/02), a temporada curta de transição 2002/03 (julho de 2002 a janeiro de 2003, edição própria) e a Premier Division
de ano civil (2003 a 2026). O Derry City (da Irlanda do Norte, na liga desde 1985/86) entra com o país NIR. Ficam de fora
a Irish League de antes de 1921 (de toda a ilha; é a da Irlanda do Norte), as barragens com a First Division e 2027.

A chave de cada temporada: "1921/22" (inverno) ou "2003" (ano civil).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "irl-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = [_t(a) for a in range(1921, 2003)] + [str(a) for a in range(2003, 2027)]
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
# o ogol dá às edições o rótulo do ano do fim ("1997" = 1996/97) e repete "2003" (2002/03 e 2003): pelo id da edição
OGOL_ID: dict[str, str] = {"1995/96": "43754", "1996/97": "205564", "2002/03": "205566", "2003": "145494"}
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {"2002/03": "ier03", "2003": "ier03a"}
OGOL_DESDE = "1996/97"   # o ogol tem os jogos desde 1996/97 (as edições de antes vêm vazias)
OGOL_COMPETICAO = "liga-rep-irlanda-116"


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def nome_oficial(t: str) -> str:
    return "League of Ireland" if ano_inicio(t) <= 1984 else "League of Ireland Premier Division"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    if "/" not in t:
        return f"{a} League of Ireland Premier Division"
    yy = str(a + 1) if a == 1999 else str(a + 1)[-2:]
    base = "League of Ireland" if a <= 1984 else "League of Ireland Premier Division"
    return f"{a}–{yy} {base}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesi), pelo ano do fim: ier49.html (1948/49), ier94.html ... ier02.html; ier03
    (2002/03), ier03a (2003), ier04 ... ier09, ier2010 ... (a de 2026 ainda não existe). Antes de 1993/94 quase todas as
    temporadas só estão em ierhist.html (as tabelas finais de 1921/22 a 2006)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"ier{str(f)[-2:]}" if f < 2010 else f"ier{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesi/{rsssf_nome(t)}.html"
