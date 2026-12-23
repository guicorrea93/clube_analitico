"""Temporadas do campeonato georgiano (geo-1), de 1990 a 2026.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): a liga da Geórgia, os 38 títulos "as independent championship" da
RSSSF (tablesg/georchamp.html): 1990 e 1991 (ano civil; 1991 é a primavera de transição), 1991/92 a 2015/16 (outono a
primavera), 2016 (temporada curta de transição, agosto a dezembro) e 2017 a 2026 (ano civil). Umaglesi Liga até 2016,
Erovnuli Liga desde 2017. Entram todas as fases dentro da liga: os grupos de 1993/94 e 1999/2000; a 1ª fase e os grupos do
título e do rebaixamento de 2000/01 a 2003/04 e de 2012/13 a 2013/14; em 2011/12, a 1ª fase e o grupo do título; o
desempate de 2003/04 (Sioni 0-2 WIT Georgia); em 2016, os grupos Red e White, a final do título em dois jogos, o playoff de
3º lugar e as duas barragens entre clubes da 1ª divisão. Ficam de fora a liga da RSS da Geórgia (1927-1989), as barragens
com a 2ª divisão (e o grupo misto de acesso e rebaixamento de 2011/12) e 2027.

A chave de cada temporada: "1990", "1991", "1991/92" ... "2015/16", "2016", "2017" ... "2026". O ano_inicio e o ano_fim
não são chave única: "1991" e "1991/92" começam no mesmo ano, "2015/16" e "2016" acabam no mesmo ano.
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "geo-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = ["1990", "1991"] + [_t(a) for a in range(1991, 2016)] + ["2016"] + [str(a) for a in range(2017, 2027)]
GRUPOS = ["1993/94", "1999/00"]   # grupos da 1ª fase e, depois, os grupos finais (a base é a matriz da Wikipédia)
INTERROMPIDA: set = set()
OGOL_COMPETICAO = "liga-georgiana"
OGOL_DESDE = "2005/06"   # o ogol tem os jogos desde 2005/06 (as edições de 1991 a 2004/05 vêm vazias); não tem 1990 nem 2016
# a edição do ogol pelo id (o seletor da página da competição, 23/12/2026)
OGOL_ID: dict[str, str] = {
    "1991": "55505", "1991/92": "55504", "1992/93": "55503", "1993/94": "55502", "1994/95": "55501", "1995/96": "55500",
    "1996/97": "55499", "1997/98": "55498", "1998/99": "55497", "1999/00": "55496", "2000/01": "55495", "2001/02": "55494",
    "2002/03": "55493", "2003/04": "55492", "2004/05": "55491", "2005/06": "1165", "2006/07": "1314", "2007/08": "1644",
    "2008/09": "6186", "2009/10": "9453", "2010/11": "19339", "2011/12": "23819", "2012/13": "48571", "2013/14": "59495",
    "2014/15": "76963", "2015/16": "88023", "2017": "104357", "2018": "122459", "2019": "131045", "2020": "141405",
    "2021": "150295", "2022": "161677", "2023": "172427", "2024": "182715", "2025": "194556", "2026": "212332",
}


def ogol_rotulo(t: str) -> str:
    return t


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1 if "/" in t else int(t[:4])


def janela(t: str) -> tuple[str, str]:
    """Primeiro e último dia possíveis da temporada (para achar data do ogol com o ano errado)."""
    if "/" in t:
        return f"{ano_inicio(t)}-07-01", f"{ano_inicio(t) + 1}-07-15"
    if t == "1991":
        return "1991-03-01", "1991-07-15"
    if t == "2016":
        return "2016-07-15", "2016-12-31"
    return f"{t}-01-01", f"{t}-12-31"


def nome_oficial(t: str) -> str:
    return "Erovnuli Liga" if ano_inicio(t) >= 2017 else "Umaglesi Liga"


def wiki_titulo(t: str) -> str:
    fim = "Erovnuli Liga" if ano_inicio(t) >= 2017 else "Umaglesi Liga"
    if t == "1999/00":
        return f"1999–2000 {fim}"
    if "/" in t:
        return f"{t[:4]}–{t[-2:]} {fim}"
    return f"{t} {fim}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesg/), pelo ano do fim: geor90 (1990), geor91 (1991), geor92 (1991/92) ...
    geor99, geor00 (1999/2000) ... geor09 (2008/09) e, desde 2009/10, com 4 dígitos (geor2010 ... geor2016); a transição
    de 2016 é geor2016a; depois, geor2017 ... geor2026."""
    if t == "2016":
        return "geor2016a"
    f = ano_fim(t)
    return f"geor{str(f)[-2:]}" if f < 2010 else f"geor{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesg/{rsssf_nome(t)}.html"
