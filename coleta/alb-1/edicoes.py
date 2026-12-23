"""Temporadas do campeonato albanês (alb-1), de 1930 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 87 títulos oficiais da lista da RSSSF (tablesa/albachamp.html,
"Number of Wins (87; does not include tournaments 1939-1942)"): 1930 a 1934, 1936 e 1937; 1945 a 1961; 1962/63 a
1966/67; 1968; 1969/70 a 2025/26. Entram as fases finais e os desempates pelo título dentro da liga (as finais de 1931,
1945, 1946 e 1948; o desempate de 1930, com os dois W.O.; o de 1961; os grupos do campeão de 1950, 1952, 1976/77,
1987/88 e 1988/89; a 2ª fase de 1996/97; o Final Four de 2023/24 e 2024/25; o grupo dos 4 de 2025/26) e o desempate
contra a queda de 1937 (Ismail Qemali x Tomori, 27/02/1938, os dois da 1ª divisão), como fase "Desempate". Ficam de
fora os torneios de guerra de 1939, 1940 e 1942 (não reconhecidos pela federação), a 1948/49 anulada (alba49.html; a de
1949 é a alba49a.html), as barragens com a 2ª divisão e 2026/27. De 1930 a 1993/94 os jogos só têm o placar (sem data
nem rodada).

A chave de cada temporada: "1930" (ano civil) ou "1962/63" (outono-primavera).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "alb-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = ([str(a) for a in (1930, 1931, 1932, 1933, 1934, 1936, 1937)] + [str(a) for a in range(1945, 1962)]
              + [_t(a) for a in range(1962, 1967)] + ["1968"] + [_t(a) for a in range(1969, 2026)])
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {"1949": "alba49a"}   # (alba49 é a 1948/49, anulada)
OGOL_COMPETICAO = "liga-albanesa"
OGOL_DESDE = "1997/98"   # o ogol só tem os jogos desde 1997/98 (as edições de antes vêm vazias)
PROXIMA = "2026/27"


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def nome_oficial(t: str) -> str:
    """Kampionati Kombëtar (o nome da RSSSF: "Kampionati të Shqipërisë") até 2002/03; Kategoria Superiore desde 2003/04
    (o nome dos artigos da Wikipédia)."""
    return "Kategoria Superiore" if ano_inicio(t) >= 2003 else "Kampionati Kombëtar"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    if "/" not in t:
        return f"{a} Albanian National Championship"
    yy = str(a + 1) if a == 1999 else str(a + 1)[-2:]
    base = "Kategoria Superiore" if a >= 2003 else "Albanian National Championship"
    return f"{a}–{yy} {base}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesa), pelo ano do fim: alba30 ... alba99, alba00 ... alba09, alba2010 ...;
    alba49a (1949)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"alba{str(f)[-2:]}" if f < 2010 else f"alba{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesa/{rsssf_nome(t)}.html"
