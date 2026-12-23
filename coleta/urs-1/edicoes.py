"""Temporadas do campeonato soviético (urs-1), de 1936 a 1991.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 54 títulos "National First Division" da lista de campeões da
RSSSF (tablesu/ussrchamp.html): 1936 primavera, 1936 outono, 1937 a 1940, 1945 a 1975, 1976 primavera, 1976 outono e
1977 a 1991. Cada edição com todas as fases da 1ª divisão: as duas fases de 1960, 1961, 1962 e 1969, os desempates pelo
título de 1964 e 1970 e o jogo de permanência de 1964 (Torpedo Kutaisi x Volga Gorkiy, os dois da 1ª divisão), os três
na fase "Desempate". Ficam de fora o 1941 (abandonado em junho, "unofficial" na RSSSF), 1942 a 1944 (não jogados), os
torneios de seleções de 1922 a 1935, as barragens com a 1ª Liga (1960, 1961, 1985 e 1990), as divisões de baixo e a Copa.

A chave de cada temporada é texto: "1936 primavera", "1936 outono", "1937", ..., "1976 primavera", "1976 outono", "1991".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "urs-1"
CACHE = RAIZ / "data" / "cache"

TEMPORADAS = (["1936 primavera", "1936 outono"] + [str(a) for a in range(1937, 1941)] + [str(a) for a in range(1945, 1976)]
              + ["1976 primavera", "1976 outono"] + [str(a) for a in range(1977, 1992)])
# temporadas em duas fases (a 1ª em grupos; a 2ª em grupos de colocação)
DUAS_FASES = {"1960", "1961", "1962", "1969"}
# empate decidido nos pênaltis: 1 ponto para quem venceu a disputa, 0 para quem perdeu
PENALTIS = {"1973"}
# limite de empates (os empates além do limite não dão ponto): 8 em 1978 e 1979, 10 de 1980 a 1988
LIMITE_EMPATES = {str(a): (8 if a < 1980 else 10) for a in range(1978, 1989)}
# o ogol tem os jogos de 1970 a 1991 (a edição de 1976 só com a primavera); antes, as edições estão vazias
OGOL_DESDE = 1970
OGOL_COMPETICAO = "liga-sovietica/1539"
# id da edição no ogol (página da competição, 23/12/2026); 1976 é uma edição só, com a primavera
OGOL_EDICAO = {"1970": "29903", "1971": "25001", "1972": "29902", "1973": "29901", "1974": "25000", "1975": "24999",
               "1976": "31223", "1977": "24998", "1978": "29900", "1979": "29899", "1980": "24997", "1981": "24996",
               "1982": "29898", "1983": "29897", "1984": "29896", "1985": "25008", "1986": "25007", "1987": "29895",
               "1988": "29894", "1989": "29893", "1990": "25006", "1991": "38919"}


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4])


def nome_oficial(t: str) -> str:
    """Os rótulos das seções da RSSSF: Grupo A (1936 a 1940), Primeiro Grupo (1945 a 1949), Classe A (1950 a 1969) e
    Liga Superior (Vysshaya Liga, 1970 a 1991)."""
    a = ano_inicio(t)
    if a <= 1940:
        return "Grupo A"
    if a <= 1949:
        return "Primeiro Grupo"
    if a <= 1969:
        return "Classe A"
    return "Liga Superior (Vysshaya Liga)"


def wiki_titulo(t: str) -> str:
    """"1936 Soviet Top League" ... "1991 Soviet Top League"; 1936 e 1976 com as duas temporadas no mesmo artigo; 1959 é
    redirecionamento para "1959 Soviet Football Championship, Class A"."""
    a = ano_inicio(t)
    if a == 1959:
        return "1959 Soviet Football Championship, Class A"
    return f"{a} Soviet Top League"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF: tabless/su36.html (as duas de 1936) ... su91.html."""
    return f"su{str(ano_inicio(t))[-2:]}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tabless/{rsssf_nome(t)}.html"
