"""Temporadas do campeonato búlgaro (bul-1), de 1924/25 a 2025/26.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): os 100 títulos da RSSSF (tablesb/bulgchamp.html) e da Wikipédia:
  1924/25-1936/37   o Campeonato Estatal em mata-mata entre os campeões regionais (12 edições; sem 1926/27, não houve);
  1937/38-1939/40   a Divisão Nacional, em pontos corridos (3 edições);
  1940/41-1947/48   o mata-mata de novo (Campeonato Estatal, depois Campeonato da República; 7 edições, sem 1943/44);
  1948/49-2025/26   a A Group (A PFG, depois Primeira Liga), com os campeonatos de ano civil de 1950 a 1958 (78 edições).
Ficam de fora 1923/24 e 1943/44 (não terminaram), 1926/27 (não houve), 1949/50 (abandonado) e 2026/27 (em andamento).

A chave de cada temporada: "1924/25" (como a RSSSF; o mata-mata de 1924/25 foi jogado em 1925) ou "1950" (ano civil).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "bul-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


MATA = [_t(a) for a in list(range(1924, 1926)) + list(range(1927, 1937)) + [1940, 1941, 1942, 1944, 1945, 1946, 1947]]
DIVISAO_NACIONAL = [_t(a) for a in range(1937, 1940)]
TEMPORADAS = sorted(MATA + DIVISAO_NACIONAL + [_t(1948)] + [str(a) for a in range(1950, 1959)] +
                    [_t(a) for a in range(1958, 2026)], key=lambda t: (int(t[:4]), len(t)))
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}
OGOL_DESDE = "1999/00"   # antes, as edições do ogol vêm vazias


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def nome_oficial(t: str) -> str:
    a = ano_fim(t)
    if t in MATA:
        return "Campeonato Estatal" if a <= 1943 else "Campeonato da República"
    if t in DIVISAO_NACIONAL:
        return "Divisão Nacional"
    if a <= 2000:
        return "A Group"
    return "A PFG" if a <= 2016 else "Primeira Liga Profissional (efbet Liga)"


def wiki_titulo(t: str) -> str:
    a, f = ano_inicio(t), ano_fim(t)
    if t in MATA:
        return f"{f} Bulgarian {'State' if f <= 1943 else 'Republic'} Football Championship"
    if "/" not in t:
        return f"{a} A Group"
    yy = f if a == 1999 else str(f)[-2:]
    if t in DIVISAO_NACIONAL:
        return f"{a}–{yy} Bulgarian National Football Division"
    return f"{a}–{yy} {'A Group' if f <= 2016 else 'First Professional Football League (Bulgaria)'}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF, pelo ano do fim: bulg25.html ... bulg40.html; de 1941 a 1992 a página única
    bulghist.html (âncoras #41 ... #92); bulg93.html ... bulg09.html, bulg2010.html ..."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    if 1941 <= f <= 1992:
        return "bulghist"
    return f"bulg{str(f)[-2:]}" if f < 2010 else f"bulg{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesb/{rsssf_nome(t)}.html"
