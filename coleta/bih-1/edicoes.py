"""Temporadas do campeonato bósnio (bih-1), de 1994/95 a 2025/26.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): os 32 títulos da lista de campeões da RSSSF (bihchamp.html) e
da Wikipédia. 1994/95: o torneio curto da NSBiH (grupos regionais, rodada preliminar e grupo final em Zenica). 1995/96
a 1999/00: a 1ª liga da NSBiH (a liga bosníaca); em 1997/98 e 1999/00, o play-off com os clubes croatas (Herceg-Bosna)
entra como fase final da edição (o campeão sai dele); em 1998/99 o play-off foi cancelado e o campeão é o da liga.
2000/01 e 2001/02: a Premijer Liga da Federação (bosníacos e croatas). Desde 2002/03, a Premijer Liga nacional (com os
clubes da Republika Srpska). 2019/20 interrompida (covid), com o Sarajevo declarado campeão. Ficam de fora as ligas da
Herceg-Bosna e da Srpska (sem os jogos nas fontes), as barragens com a 2ª divisão e 2026/27.

A chave de cada temporada: "1994/95".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "bih-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = [_t(a) for a in range(1994, 2026)]
GRUPOS: list[str] = []
INTERROMPIDA: set = {"2019/20"}   # parada pela covid-19 depois da 22ª rodada (de 33); a tabela valeu como final
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}
OGOL_DESDE = "2002/03"   # o ogol tem os jogos desde 2002/03 (2000/01 e 2001/02 vêm vazias; antes, não há edição)


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ogol_competicao(t: str) -> str:
    return "liga-bosnia"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    if a <= 1999:
        return "Primeira Liga da Bósnia e Herzegovina (NSBiH)"
    if a <= 2001:
        return "Premijer Liga da Bósnia e Herzegovina (Federação)"
    return "Premijer Liga da Bósnia e Herzegovina"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    yy = str(a + 1) if a == 1999 else str(a + 1)[-2:]
    base = "First League of Bosnia and Herzegovina" if a <= 1999 else "Premier League of Bosnia and Herzegovina"
    return f"{a}–{yy} {base}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF, pelo ano do fim: bih95.html ... bih09.html, bih2010.html ... (tablesb)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"bih{str(f)[-2:]}" if f < 2010 else f"bih{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesb/{rsssf_nome(t)}.html"
