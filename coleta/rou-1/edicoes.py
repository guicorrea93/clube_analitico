"""Temporadas do campeonato romeno (rou-1), de 1909/10 a 2025/26.

Escopo (Guilherme, 16/12/2026, opção A e identidade 1): os 108 títulos da RSSSF (tablesr/roemchamp.html) e da Wikipédia:
  1909/10-1920/21   torneios de Bucareste e Ploiești (9 edições; sem 1916-1919, guerra): só a tabela final, sem jogos; a
                    RSSSF duvida dos títulos do Venus em 1919/20 e 1920/21 (anotado);
  1921/22-1931/32   o campeonato nacional em mata-mata entre os campeões regionais (11 edições);
  1932/33-1940/41   a Divizia A (1932/33 e 1933/34 em dois grupos e final);
  1946/47-2025/26   a Divizia A (Liga I desde 2006/07), com os campeonatos de ano civil de 1950 a 1956.
Ficam de fora 1941/42 e 1943/44 a 1945/46 (sem campeonato), o torneio de guerra de 1942/43 (não oficial) e 2026/27 (em
andamento).

A chave de cada temporada: "1909/10" ou "1950" (ano civil).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "rou-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


ANTIGAS = [_t(a) for a in range(1909, 1916)] + ["1919/20", "1920/21"]       # 1909/10 a 1915/16, 1919/20, 1920/21
MATA = [_t(a) for a in range(1921, 1932)]                                  # 1921/22 a 1931/32
GRUPOS = ["1932/33", "1933/34"]                                            # dois grupos e final
TEMPORADAS = (ANTIGAS + MATA + [_t(a) for a in range(1932, 1941)] + [_t(a) for a in range(1946, 1949)]
              + [str(a) for a in range(1950, 1957)] + [_t(a) for a in range(1957, 2026)])
OGOL_DESDE = "1946/47"   # antes, a página da edição no ogol vem sem jogos
# o ogol rotula os campeonatos de ano civil de 1954 a 1956 com o ano seguinte (a edição "1955" tem os jogos de 1954, a
# "1956" os de 1955 e a "1956/57" os de 1956); os arquivos ficam com a chave da temporada
OGOL_ROTULO = {"1954": "1955", "1955": "1956", "1956": "1956/57"}


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    if t in ANTIGAS:
        return "Campionatul de Fotbal (Bucareste e Ploiești)"
    if t in MATA:
        return "Campionatul Național"
    return "Liga I" if a >= 2006 else "Divizia A"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    base = "Liga I" if a >= 2006 else "Divizia A"
    return f"{a}–{str(a + 1)[-2:]} {base}" if "/" in t else f"{a} {base}"


def rsssf_url(t: str) -> str:
    """Página da temporada na RSSSF desde 1998/99 (roem99.html ... roem09.html, roem2010.html ...); antes, roemhist.html."""
    f = ano_fim(t)
    if f < 1999:
        return "https://www.rsssf.org/tablesr/roemhist.html"
    return f"https://www.rsssf.org/tablesr/roem{str(f)[-2:] if f < 2010 else f}.html"
