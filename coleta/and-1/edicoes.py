"""Temporadas do campeonato andorrano (and-1), de 1994/95 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção B e identidade 1): a lista inteira de campeões da RSSSF (tablesa/andochamp.html), os
32 títulos de 1994/95 a 2025/26 da Primera Divisió:
  1994/95            o título amador de antes da liga da FAF (que a federação reconhece): só o campeão (ANTIGAS);
  1995/96            a 1ª temporada da liga da FAF: só a tabela final (SO_TABELA);
  1996/97-2025/26    os jogos: a matriz da Wikipédia com as rodadas da RSSSF (as datas delas: parte das rodadas em
                     1996/97, as rodadas 12 a 22 em 1997/98, todas desde 1998/99) e, desde 2008/09, o ogol.
Ficam de fora as barragens com a Segona Divisió (Partit de Promoció) e 2026/27.

A chave de cada temporada: "1994/95" ... "1999/00" ... "2025/26".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "and-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


ANTIGAS = ["1994/95"]                          # só o campeão
SO_TABELA = ["1995/96"]                        # só a tabela final
WIKI = [_t(a) for a in range(1996, 2026)]      # 1996/97-2025/26: os jogos
TEMPORADAS = ANTIGAS + SO_TABELA + WIKI
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
# a edição do ogol pelo id (as de 1995/96 a 2007/08 vêm vazias)
OGOL_ID: dict[str, str] = {
    "2008/09": "4523", "2009/10": "13067", "2010/11": "18150", "2011/12": "31285", "2012/13": "48504",
    "2013/14": "60535", "2014/15": "70812", "2015/16": "88428", "2016/17": "98389", "2017/18": "111456",
    "2018/19": "125446", "2019/20": "142377", "2020/21": "149192", "2021/22": "157334", "2022/23": "166303",
    "2023/24": "176351", "2024/25": "188309", "2025/26": "202423", "2026/27": "222091",
}
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}
OGOL_DESDE = "2008/09"   # o ogol tem os jogos desde 2008/09 (as edições de 1995/96 a 2007/08 vêm vazias)


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ogol_competicao(t: str) -> str:
    return "liga-andorra"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def janela(t: str) -> tuple[str, str]:
    """Primeiro e último dia possíveis da temporada (para achar data do ogol com o ano errado)."""
    return f"{ano_inicio(t)}-07-01", f"{ano_inicio(t) + 1}-08-15"


def nome_oficial(t: str) -> str:
    if t == "1994/95":
        return "Lliga andorrana (amadora, antes da FAF)"
    return "Primera Divisió"


def wiki_titulo(t: str) -> str:
    if t == "1999/00":
        return "1999–2000 Primera Divisió"
    return f"{t[:4]}–{t[-2:]} Primera Divisió"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesa/), pelo ano do fim: ando96 ... ando09 (1999/2000 = ando00) e, desde
    2009/10, com 4 dígitos (ando2010 ... ando2026). 1994/95 não tem página."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"ando{str(f)[-2:]}" if f < 2010 else f"ando{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesa/{rsssf_nome(t)}.html"
