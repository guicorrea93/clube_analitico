"""Temporadas do campeonato eslovaco (svk-1), de 1993/94 a 2025/26.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): a liga da Eslováquia independente (Superliga / I. liga, depois
Niké liga), as 33 temporadas de 1993/94 a 2025/26 (Slovan Bratislava 16, Žilina 7, Inter Bratislava, Košice, Artmedia e
Trenčín 2, Ružomberok e Spartak Trnava 1). Ficam de fora a liga do Estado eslovaco da Segunda Guerra (1939/40 a
1943/44), os anos na liga tchecoslovaca (1945 a 1993, no tch-1), as barragens com a 2ª divisão e 2026/27.

A chave de cada temporada: "1993/94".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "svk-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = [_t(a) for a in range(1993, 2026)]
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
    return "Superliga" if ano_inicio(t) <= 2010 else "I. liga (Niké liga)"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    base = "Slovak Superliga" if a <= 2010 else "Slovak First Football League"
    return f"{a}–{a + 1 if a == 1999 else str(a + 1)[-2:]} {base}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF, pelo ano do fim: slow94.html ... slow09.html, slow2010.html ..."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"slow{str(f)[-2:]}" if f < 2010 else f"slow{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tabless/{rsssf_nome(t)}.html"
