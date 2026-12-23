"""Temporadas do campeonato islandês (isl-1), de 1912 a 2026.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): os 115 títulos da lista da RSSSF (tablesi/ijschamp.html), um
por ano, de 1912 a 2026 (a temporada de 2026, de abril a outubro, já acabou). A 1ª divisão é a Úrvalsdeild (a "Besta
deild karla" desde 2022). 1913 e 1914 entram só com o campeão (o Fram foi o único inscrito: sem jogos). Os desempates
entre clubes da 1ª divisão (título, rebaixamento, vaga europeia) entram como fase "Desempate". 1929: a eliminatória de
duas derrotas, como mata-mata. 1953: dois grupos e a final. 2020: interrompido pela covid, com o campeão declarado pela
média de pontos. Ficam de fora as barragens com a 2ª divisão (1968, 1969, 1975 e 1976) e 2027. Até 1954 não havia 2ª
divisão (o campeonato era dos inscritos): ninguém caiu.

A chave de cada temporada: "1912" (ano civil).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "isl-1"
CACHE = RAIZ / "data" / "cache"

TEMPORADAS = [str(a) for a in range(1912, 2027)]
SEM_JOGOS = {"1913", "1914"}   # o Fram foi o único inscrito: campeão sem jogos (ijshist: "only participant")
GRUPOS: list[str] = []
INTERROMPIDA: set = {"2020"}   # parado em 07/10/2020 pela covid, encerrado em 30/10/2020: média de pontos por jogo
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}
OGOL_COMPETICAO = "liga-islandesa"
# o ogol só tem os jogos de 1955, 1956 e desde 1970 (as outras edições vêm vazias)
OGOL_COM_JOGOS = {"1955", "1956"} | {str(a) for a in range(1970, 2028)}
RSSSF_DESDE = 1955   # páginas de temporada (ijs55.html ... ijs09.html, ijs2010.html ...); antes, só a ijshist.html


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4])


def pais_liga(t: str) -> str:
    return "Islândia"


def nome_oficial(t: str) -> str:
    """Até 1954, o campeonato islandês ainda sem divisões (Íslandsmót); 1. deild de 1955 a 1996 (a RSSSF: "1. deild" em
    1995 e 1996); Úrvalsdeild de 1997 a 2021 (a RSSSF dá os nomes de patrocínio de 1997 e 1998 e "Urvalsdeild" desde 1999);
    Besta deild karla desde 2022."""
    a = ano_inicio(t)
    if a >= 2022:
        return "Besta deild karla"
    return "Úrvalsdeild" if a >= 1997 else "1. deild" if a >= 1955 else "Íslandsmót"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    return f"{a} Besta deild karla" if a >= 2022 else f"{a} Úrvalsdeild"


def rsssf_nome(t: str) -> str | None:
    """A página da temporada na RSSSF: ijs55.html ... ijs99.html, ijs00.html ... ijs09.html, ijs2010.html ...; antes de
    1955, nenhuma (a tabela vem da ijshist.html)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    a = ano_inicio(t)
    if a < RSSSF_DESDE:
        return None
    return f"ijs{str(a)[-2:]}" if a < 2010 else f"ijs{a}"


def rsssf_url(t: str) -> str | None:
    n = rsssf_nome(t)
    return f"https://www.rsssf.org/tablesi/{n}.html" if n else None
