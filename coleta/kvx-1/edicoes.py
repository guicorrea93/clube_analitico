"""Temporadas do campeonato kosovar (kvx-1), de 1991/92 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 33 títulos "as independent entity in football" da lista de
campeões da RSSSF (tablesk/kosovochamp.html):
  1991/92-1995/96    a liga paralela da FFK (não reconhecida na época): só o campeão, sem jogos (ANTIGAS);
  1996/97            a mesma liga: só a tabela final da RSSSF, cujos números não fecham (SO_TABELA);
  1999/00 e 2000/01  a Superliga depois da guerra: a tabela final (e, em 1999/00, a 14ª rodada) (SO_TABELA);
  2001/02-2006/07    os jogos das rodadas da RSSSF, com data (e autores em parte de 2003/04 a 2006/07) (SO_RSSSF);
  2007/08-2015/16    a matriz da Wikipédia, com a rodada e a data das rodadas da RSSSF;
  2016/17-2025/26    o ogol, conferido com a matriz da Wikipédia e com a RSSSF.
Ficam de fora 1997/98 (abandonada), 1998/99 (não disputada), a liga provincial iugoslava (1945 a 1990/91), as barragens
com a Liga e Parë e 2026/27.

A chave de cada temporada: "1991/92".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "kvx-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


ANTIGAS = [_t(a) for a in range(1991, 1996)]                 # 1991/92-1995/96: só o campeão
SO_TABELA = ["1996/97", "1999/00", "2000/01"]                # só a tabela final da RSSSF
SO_RSSSF = [_t(a) for a in range(2001, 2007)]                # 2001/02-2006/07: as rodadas da RSSSF
WIKI = [_t(a) for a in range(2007, 2026)]                    # 2007/08-2025/26: os artigos da Wikipédia
TEMPORADAS = ANTIGAS + SO_TABELA + SO_RSSSF + WIKI
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}
OGOL_DESDE = "2016/17"   # o ogol tem as edições desde 1990/91, mas só há jogos desde 2016/17 (as de antes vêm vazias)


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ogol_competicao(t: str) -> str:
    return "liga-kosovo"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    if a <= 1996:
        return "Liga e Kosovës (liga independente da FFK)"
    return "Superliga e Kosovës"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    return f"{a}–{str(a + 1)[-2:]} Football Superleague of Kosovo"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF, pelo ano do fim: kosovo97.html, kosovo00.html ... kosovo09.html, kosovo2010.html
    ... kosovo2026.html (tablesk). De 1991/92 a 1995/96 não há página."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"kosovo{str(f)[-2:]}" if f < 2010 else f"kosovo{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesk/{rsssf_nome(t)}.html"
