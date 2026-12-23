"""Temporadas do campeonato cazaque (kaz-1), de 1992 a 2026.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): a liga do Cazaquistão independente, os 35 títulos da RSSSF ("as
independent championship", tablesk/kazchamp.html), um por ano civil, com todas as fases de cada edição (os grupos da 1ª
fase e da fase final de 1992 e 1993; a 1ª fase e os grupos do título e do rebaixamento de 2002, 2010, 2011 e 2013 a 2016).
Os jogos de ouro pelo título (1997 Irtysh x Taraz, 2000 Zhenis x Access GoldenGrain, 2008 Aktobe x Tobol) entram na
edição, como a final de 1996 no rus-1. 2020 foi interrompida pela covid, com campeão reconhecido (Kairat). Ficam de fora a
liga da RSS Cazaque (1936 a 1991), as barragens com a 1ª Liga e 2027.

A chave de cada temporada é o ano: "1992" ... "2026".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "kaz-1"
CACHE = RAIZ / "data" / "cache"

TEMPORADAS = [str(a) for a in range(1992, 2027)]
GRUPOS = ["1992", "1993"]        # grupos da 1ª fase e, depois, os grupos finais (a base é a matriz da Wikipédia)
INTERROMPIDA = {"2020"}          # covid: parada em março, retomada em julho e agosto; o Ertis abandonou
OGOL_COMPETICAO = "liga-cazaque"
OGOL_DESDE = "2007"              # o ogol tem os jogos desde 2007 (as edições de 1992 a 2006 vêm vazias)


def ogol_rotulo(t: str) -> str:
    return t


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4])


def janela(t: str) -> tuple[str, str]:
    """Primeiro e último dia possíveis da temporada."""
    return f"{t}-01-01", f"{t}-12-31"


def nome_oficial(t: str) -> str:
    a = int(t)
    return ("Campeonato Cazaque (Liga Superior)" if a <= 2001 else "Super Liga do Cazaquistão" if a <= 2007
            else "Premier Liga do Cazaquistão")


def wiki_titulo(t: str) -> str:
    return f"{t} Kazakhstan Premier League"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesk/): kaz92 ... kaz09 (ano com 2 dígitos) e kaz2010 ... kaz2026."""
    a = int(t)
    return f"kaz{str(a)[-2:]}" if a < 2010 else f"kaz{a}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesk/{rsssf_nome(t)}.html"
