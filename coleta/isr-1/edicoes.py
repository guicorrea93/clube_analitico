"""Temporadas do campeonato israelense (isr-1), de 1949/50 a 2025/26.

Escopo (Guilherme, 16/12/2026, opção A e identidade 1): os 74 campeões do Estado de Israel: a Israeli League (1949/50), a
Liga Alef (1951/52 a 1954/55), a Liga Leumit (1955/56 a 1998/99) e a Israeli Premier League (Ligat ha'Al, desde
1999/00). Não houve campeonato em 1950/51 e 1952/53; o de 1966 a 1968 foi um só, de duas temporadas ("1966/68").
Ficam de fora a Liga da Palestina (1931/32 a 1946/47, no Mandato Britânico; a federação conta 8 títulos dela), as
barragens com a 2ª divisão e 2026/27 (em andamento).

A chave de cada temporada: "1949/50" ou, a de duas temporadas, "1966/68".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "isr-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = (["1949/50", "1951/52"] + [_t(a) for a in range(1953, 1966)] + ["1966/68"]
              + [_t(a) for a in range(1968, 2026)])
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {"1966/68": "1967/68"}
# a RSSSF: israhist.html (seções pelo ano do fim) até 1987/88, salvo 1985/86 (isra86.html); depois isra89.html ...
# isra09.html, isra2010.html ...
RSSSF_PAGINA = {"1985/86": "isra86"}


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return 1968 if t == "1966/68" else int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    return ("Israeli League" if a == 1949 else "Liga Alef" if a < 1955 else "Liga Leumit" if a < 1999
            else "Ligat ha'Al")


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    base = ("Israeli League" if a == 1949 else "Liga Alef" if a < 1955 else "Liga Leumit" if a < 1999
            else "Israeli Premier League")
    if t == "1966/68":
        return f"1966–68 {base}"
    return f"{a}–{a + 1 if a == 1999 else str(a + 1)[-2:]} {base}"


def rsssf_nome(t: str) -> str:
    """O nome da página da RSSSF (sem .html); "israhist" para as temporadas até 1987/88, menos 1985/86."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    if f <= 1988:
        return "israhist"
    return f"isra{str(f)[-2:]}" if f < 2010 else f"isra{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesi/{rsssf_nome(t)}.html"
