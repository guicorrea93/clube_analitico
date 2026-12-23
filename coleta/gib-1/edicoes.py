"""Temporadas do campeonato gibraltino (gib-1), de 1907/08 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 112 títulos da lista de campeões da RSSSF (tablesg/gibchamp.html):
119 temporadas menos as 7 sem campeão (1915/16, 1941/42 a 1944/45, 1977/78 e 2019/20, esta anulada pela covid).
  1907/08-1998/99   quase todas só com o campeão (ANTIGAS), como as antigas do kvx-1; com a tabela final da RSSSF
                    (SO_TABELA): 1950/51 (e o desempate do título), 1951/52, 1993/94, 1994/95 e 1998/99 (parcial);
  1999/00-2010/11   os jogos das rodadas da RSSSF (SO_RSSSF; 1999/00 sem datas);
  2011/12-2012/13   a matriz da Wikipédia, com a rodada e a data das rodadas da RSSSF;
  2013/14-2025/26   o ogol, conferido com a matriz da Wikipédia e com a RSSSF (2025/26: a RSSSF só tem as tabelas).
Ficam de fora os 11 "campeões" de 1895/96 a 1905/06 da Wikipédia (a RSSSF diz que a primeira liga é de 1907), 2019/20
(null and void), as barragens com a 2ª divisão e 2026/27.

A chave de cada temporada: "1907/08".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "gib-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


# temporadas sem campeão na lista da RSSSF ("no competition" e "season abandoned")
SEM_CAMPEAO = ["1915/16", "1941/42", "1942/43", "1943/44", "1944/45", "1977/78", "2019/20"]
SO_TABELA = ["1950/51", "1951/52", "1993/94", "1994/95", "1998/99"]             # só a tabela final da RSSSF
ANTIGAS = [_t(a) for a in range(1907, 1999) if _t(a) not in SEM_CAMPEAO + SO_TABELA]   # só o campeão
SO_RSSSF = [_t(a) for a in range(1999, 2011)]                                  # 1999/00-2010/11: as rodadas da RSSSF
WIKI = [_t(a) for a in range(2011, 2026) if _t(a) not in SEM_CAMPEAO]          # 2011/12-2025/26: a Wikipédia
TEMPORADAS = sorted(ANTIGAS + SO_TABELA) + SO_RSSSF + WIKI
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
# o id da edição no ogol (o seletor da competição "liga-gibraltina/2631", consulta de 23/12/2026; o endereço sem o id cai
# na página "Competições")
OGOL_ID: dict[str, str] = {
    "2013/14": "66109", "2014/15": "75146", "2015/16": "96399", "2016/17": "107924", "2017/18": "122137",
    "2018/19": "126086", "2020/21": "148632", "2021/22": "156940", "2022/23": "166511", "2023/24": "176556",
    "2024/25": "189070", "2025/26": "215451", "2026/27": "221824",
}
RSSSF_PAGINA: dict[str, str] = {"1907/08": "gib1908"}
OGOL_DESDE = "2013/14"   # o ogol tem as edições antigas vazias (1950/51, 1984/85, 1999/00...) e 2012/13 pela metade


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ogol_competicao(t: str) -> str:
    return "liga-gibraltina/2631"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    """Os nomes das fontes: a "Gibraltar Foot-ball League" de 1907 (RSSSF, gib1908 e gibchamp), a "Senior League" da GFA
    (RSSSF, 1950/51 e 1951/52), a First Division (RSSSF, desde 1952/53), a Premier Division (2012/13 a 2018/19), a
    National League (2019/20 a 2021/22) e a Gibraltar Football League (desde 2022/23; os artigos da Wikipédia)."""
    a = ano_inicio(t)
    if a <= 1949:
        return "Gibraltar Football League"
    if a <= 1951:
        return "GFA Senior League"
    if a <= 2011:
        return "First Division"
    if a <= 2018:
        return "Premier Division"
    if a <= 2021:
        return "National League"
    return "Gibraltar Football League"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    base = ("Gibraltar Premier Division" if a <= 2018 else "Gibraltar National League" if a <= 2021 else
            "Gibraltar Football League")
    return f"{a}–{str(a + 1)[-2:]} {base}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesg), pelo ano do fim: gib1908 (1907/08), gib51 ... gib99, gib00 ... gib09,
    gib2010 ... gib2026."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"gib{str(f)[-2:]}" if f < 2010 else f"gib{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesg/{rsssf_nome(t)}.html"
