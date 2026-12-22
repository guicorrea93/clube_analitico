"""Temporadas do campeonato esloveno (svn-1), de 1991/92 a 2025/26.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): a PrvaLiga da Eslovênia independente, as 35 temporadas de
1991/92 a 2025/26 (Maribor 16, Olimpija antigo 4, Olimpija novo 4, Gorica 4, Celje 3, Domžale 2, Koper 1, Mura 1).
Ficam de fora a liga da república da Eslovênia na Iugoslávia (1920 a 1991, regional, abaixo da 1ª divisão iugoslava),
as barragens com a 2ª divisão e 2026/27 (em andamento).

A chave de cada temporada: "1991/92".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "svn-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = [_t(a) for a in range(1991, 2026)]
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    return "PrvaLiga"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    return f"{a}–{a + 1 if a == 1999 else str(a + 1)[-2:]} Slovenian PrvaLiga"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF, pelo ano do fim: slov92.html ... slov09.html, slov2010.html ..."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"slov{str(f)[-2:]}" if f < 2010 else f"slov{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tabless/{rsssf_nome(t)}.html"
