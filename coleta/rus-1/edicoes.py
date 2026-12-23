"""Temporadas do campeonato russo (rus-1), de 1992 a 2025/26.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): a liga da Rússia depois da URSS, as 34 temporadas da lista de
campeões da RSSSF: a Top Liga (1992 a 1997), a Top Divisão (1998 a 2001) e a Premier Liga (desde 2002). Ano civil de
1992 a 2010; 2011/12 é uma edição só, de 18 meses (março de 2011 a maio de 2012: a fase regular e os grupos do título e
do rebaixamento); outono-primavera desde 2012/13. Entram os desempates pelo título dentro da liga (a final de 1996,
Spartak x Alania, e o jogo de ouro de 2002, CSKA x Lokomotiv). Ficam de fora a liga soviética (1936 a 1991, competição à
parte), as barragens com a 2ª divisão e 2026/27.

A chave de cada temporada: "1992" (ano civil, até 2010) ou "2011/12".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "rus-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = [str(a) for a in range(1992, 2011)] + [_t(a) for a in range(2011, 2026)]
GRUPOS = ["1992"]                 # dois grupos e, depois, o grupo do título e o do rebaixamento
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
OGOL_COMPETICAO = "liga-russa"


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    return "Top Liga" if a <= 1997 else "Top Divisão" if a <= 2001 else "Premier Liga"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    if "/" in t:
        return f"{a}–{str(a + 1)[-2:]} Russian Premier League"
    base = "Russian Top League" if a <= 1997 else "Russian Top Division" if a <= 2001 else "Russian Premier League"
    return f"{a} {base}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesr), pelo ano do fim: rus92.html ... rus09.html, rus2010.html, rus2012.html
    (= 2011/12) ... rus2026.html."""
    f = ano_fim(t)
    return f"rus{str(f)[-2:]}" if f < 2010 else f"rus{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesr/{rsssf_nome(t)}.html"
