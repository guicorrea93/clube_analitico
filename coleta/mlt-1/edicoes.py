"""Temporadas do campeonato maltês (mlt-1), de 1909/10 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 111 títulos da lista da RSSSF (tablesm/maltchamp.html), de
1909/10 a 2025/26; ficam de fora 1910/11, 1915/16 e 1940/41 a 1943/44 (não disputados). Cada edição com todas as fases:
os grupos e os pools de 1978/79 e 1983/84, as fases do título e do rebaixamento com a metade dos pontos (regulamento,
não punição), e em 2024/25 e 2025/26 os dois turnos (Opening e Closing, com Top Six e Play-Out), a Final Four e a
barragem de rebaixamento entre clubes da 1ª divisão. Os desempates pelo título e os de colocação entre clubes da 1ª
divisão entram como "Desempate". Ficam de fora as barragens com a 2ª divisão, os play-offs de vaga europeia e 2026/27.
Antes de 2008/09 os jogos só têm o placar (a matriz da Wikipédia), com a data da RSSSF desde 1996/97, quando ela tem.

A chave de cada temporada: "1909/10" (outono-primavera, em todas).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "mlt-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


# (sem campeonato: 1910/11, 1915/16 e 1940/41 a 1943/44, a guerra; RSSSF, maltchamp.html)
NAO_DISPUTADAS = {1910, 1915, 1940, 1941, 1942, 1943}
TEMPORADAS = [_t(a) for a in range(1909, 2026) if a not in NAO_DISPUTADAS]
GRUPOS: list[str] = []
# 2019/20 (a covid: Floriana campeão por voto do conselho da MFA) e 2020/21 (abandonada depois da 23ª rodada)
INTERROMPIDA: set = {"2019/20", "2020/21"}
OGOL_COMPETICAO = "liga-maltesa/513"
OGOL_DESDE = "2008/09"   # o ogol só tem os jogos desde 2008/09 (as edições de antes vêm vazias)
PROXIMA = "2026/27"
# a página da competição no ogol não tem o seletor de edições (ogol.edicoes): os ids, pelos links dela
OGOL_ID: dict[str, str] = {
    "2008/09": "4898", "2009/10": "9543", "2010/11": "16245", "2011/12": "35848", "2012/13": "52749",
    "2013/14": "61071", "2014/15": "70862", "2015/16": "88268", "2016/17": "98549", "2017/18": "112597",
    "2018/19": "125774", "2019/20": "136543", "2020/21": "147830", "2021/22": "156847", "2022/23": "166532",
    "2023/24": "176676", "2024/25": "187764", "2025/26": "213392", "2026/27": "219953",
}


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    """First Division até 1979/80; Premier League desde 1980/81 (Wikipédia, "Maltese Premier League")."""
    return "Maltese Premier League" if ano_inicio(t) >= 1980 else "Maltese First Division"


def wiki_titulo(t: str) -> str:
    """"1909–10 Maltese Premier League" em todas as temporadas (também na era da First Division); "1999–2000"."""
    a = ano_inicio(t)
    yy = str(a + 1) if a == 1999 else str(a + 1)[-2:]
    return f"{a}–{yy} Maltese Premier League"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesm), pelo ano do FIM: malt93 (1992/93) ... malt99, malt00 (1999/2000) ...
    malt09 (2008/09), malt2010 (2009/10) ... malt2026 (2025/26). Antes de 1992/93 só a malthist.html (as tabelas finais
    de 1909/10 a 1998/99)."""
    f = ano_fim(t)
    return f"malt{str(f)[-2:]}" if f < 2010 else f"malt{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesm/{rsssf_nome(t)}.html"
