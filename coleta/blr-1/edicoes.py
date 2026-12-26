"""Temporadas do campeonato bielorrusso (blr-1), de 1992 a 2026.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): a Vysheyshaya Liga da Bielorrússia independente, as 36 temporadas
"as independent championship" da RSSSF (tablesw/witrchamp.html), com todas as fases de cada edição (os 3 turnos de 2010 a
2012; a 1ª fase e os grupos do título e do rebaixamento de 2013 e 2014). 2022 entra sem campeão: o título do Shakhtyor
foi cassado em 11/05/2023 e a federação declarou que não houve campeão (a prata do Energetik-BGU também foi cassada).
Ficam de fora a liga da RSS da Bielorrússia (1922 a 1991), as barragens com a 1ª Liga e 2027.

1992: primavera (abril a junho), turno único, a 1ª temporada do país independente; outono-primavera de 1992/93 a 1994/95;
o outono de transição de 1995 (turno único); ano civil desde 1996.

A chave de cada temporada: "1992", "1992/93", "1993/94", "1994/95", "1995", "1996" ... "2026".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "blr-1"
CACHE = RAIZ / "data" / "cache"

TEMPORADAS = ["1992", "1992/93", "1993/94", "1994/95", "1995"] + [str(a) for a in range(1996, 2027)]
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_COMPETICAO = "liga-bielorrussa"
OGOL_DESDE = "1999"      # o ogol tem os jogos desde 1999 (as edições de 1992 a 1998 vêm vazias)
# a edição do ogol pelo id (o seletor da página "liga-bielorrussa" em 23/12/2026; numa das vezes o ogol devolveu a página
# de outra competição, com o seletor dela, e por isso os ids ficam aqui)
OGOL_ID: dict[str, str] = {
    "1999": "35637", "2000": "209515", "2001": "35634", "2002": "35633", "2003": "35632", "2004": "35631",
    "2005": "1098", "2006": "1261", "2007": "1470", "2008": "2045", "2009": "7485", "2010": "14607", "2011": "20946",
    "2012": "41500", "2013": "57081", "2014": "69529", "2015": "79872", "2016": "98541", "2017": "104230",
    "2018": "122548", "2019": "131684", "2020": "142375", "2021": "151213", "2022": "162438", "2023": "172736",
    "2024": "184409", "2025": "195516", "2026": "213417",
}
# a RSSSF chama 1992/93 de "1993", 1993/94 de "1994", 1994/95 de "1995a" e o outono de 1995 de "1995b"
RSSSF_PAGINA: dict[str, str] = {"1992": "witr92", "1992/93": "witr93", "1993/94": "witr94", "1994/95": "witr95",
                                "1995": "witr95b"}


def ogol_rotulo(t: str) -> str:
    return t


def ogol_competicao(t: str) -> str:
    return OGOL_COMPETICAO


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1 if "/" in t else int(t[:4])


def janela(t: str) -> tuple[str, str]:
    """Primeiro e último dia possíveis da temporada (para achar data do ogol com o ano errado)."""
    if "/" in t:
        return f"{ano_inicio(t)}-07-01", f"{ano_inicio(t) + 1}-07-15"
    if t == "1992":
        return "1992-04-01", "1992-06-30"
    if t == "1995":   # (de 10/07 a 06/11/1995: Wikipédia ru, "Чемпионат Белоруссии по футболу 1995")
        return "1995-07-01", "1995-12-15"
    return f"{t}-01-01", f"{t}-12-31"


def nome_oficial(t: str) -> str:
    return "Vysheyshaya Liga da Bielorrússia"


def wiki_titulo(t: str) -> str:
    if "/" in t:
        return f"{t[:4]}–{t[-2:]} Belarusian Premier League"
    return f"{t} Belarusian Premier League"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesw/): witr92 ... witr09 (ano com 2 dígitos; ver RSSSF_PAGINA para as de
    1992 a 1995) e witr2010 ... witr2026."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    a = int(t)
    return f"witr{str(a)[-2:]}" if a < 2010 else f"witr{a}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesw/{rsssf_nome(t)}.html"
