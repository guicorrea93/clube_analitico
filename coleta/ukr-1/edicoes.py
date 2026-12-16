"""Temporadas do campeonato ucraniano (ukr-1), de 1992 a 2025/26.

Escopo (Guilherme, 16/12/2026, opção A e identidade 1): a Vyshcha Liha (1992 a 2007/08) e a Premier League (desde
2008/09), as 35 temporadas desde a independência: 34 campeões (Dynamo Kyiv 17, Shakhtar Donetsk 16, Tavriya Simferopol 1)
e 2021/22, interrompida na 18ª rodada pela invasão russa, sem campeão. 1992 (primavera) em dois grupos e final.
Ficam de fora os campeonatos da república soviética da Ucrânia (1921 a 1991, abaixo da liga soviética), as barragens
com a 2ª divisão e 2026/27 (em andamento).

A chave de cada temporada: "1992" (ano civil) ou "1992/93".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "ukr-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = ["1992"] + [_t(a) for a in range(1992, 2026)]
GRUPOS = ["1992"]                 # dois grupos e final
INTERROMPIDA = {"2021/22"}        # parou na 18ª rodada (invasão russa), sem campeão
# o ogol rotula a primavera de 1992 como "1991/92"
OGOL_ROTULO = {"1992": "1991/92"}


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def nome_oficial(t: str) -> str:
    return "Premier League" if ano_inicio(t) >= 2008 else "Vyshcha Liha"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    base = "Ukrainian Premier League" if a >= 2008 else "Vyshcha Liha"
    if "/" not in t:
        return f"{a} {base}"
    return f"{a}–{a + 1 if a == 1999 else str(a + 1)[-2:]} {base}"


def rsssf_url(t: str) -> str:
    """Página da temporada na RSSSF, pelo ano em que termina: oekr92.html (1992), oekr93.html ... oekr09.html,
    oekr2010.html ..."""
    f = ano_fim(t)
    return f"https://www.rsssf.org/tableso/oekr{str(f)[-2:] if f < 2010 else f}.html"
