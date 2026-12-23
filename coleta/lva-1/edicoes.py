"""Temporadas do campeonato letão (lva-1), de 1922 a 2026.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): os 54 títulos da Letônia independente na lista da RSSSF
(tablesl/letchamp.html, "as independent nation"):
  1922-1926          o campeonato letão (o grupo de Riga e o jogo ou o torneio final com a província);
  1927-1936          a Virslīga de ano civil;
  1937/38-1939/40    a Virslīga de outono-primavera (não houve campeão em 1937, na mudança de calendário);
  1991-2026          o campeonato da Letônia de novo independente (1991 ainda com o nome da RSS; Virslīga desde 1992).
Ficam de fora 1921 (abandonado), 1940/41 e 1941 (interrompidos), os de 1942 a 1945 (guerra e ocupação), a liga da RSS da
Letônia (1946-1990), as barragens com a 2ª divisão e 2027.

A chave de cada temporada: "1922" (ano civil) ou "1937/38" (outono-primavera). Os dois tipos não se cruzam.
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "lva-1"
CACHE = RAIZ / "data" / "cache"

ANTIGAS = [str(a) for a in range(1922, 1927)]                       # 1922-1926: campeonato letão (Riga + província)
VIRSLIGA_ANTIGA = [str(a) for a in range(1927, 1937)]               # 1927-1936
OUTONO = [f"{a}/{str(a + 1)[-2:]}" for a in range(1937, 1940)]       # 1937/38-1939/40
MODERNAS = [str(a) for a in range(1991, 2027)]                       # 1991-2026
TEMPORADAS = ANTIGAS + VIRSLIGA_ANTIGA + OUTONO + MODERNAS
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}
OGOL_DESDE = "2005"   # o ogol tem as edições de 1992 a 2026, mas as de antes de 2005 vêm vazias (2008 só com a 1ª fase)


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def pre_guerra(t: str) -> bool:
    return ano_inicio(t) < 1945


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    if a <= 1926:
        return "Campeonato Letão"
    if a < 1945:
        return "Virslīga"
    if a == 1991:
        return "Campeonato Letão (Augstākā līga da RSS da Letônia)"
    return "Virslīga" if a <= 2007 or a >= 2013 else "Virslīga (LMT Virslīga)"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    if a <= 1926:
        return f"{a} Latvian Football Championship"
    if "/" in t:
        return f"{a}–{str(a + 1)[-2:]} Latvian Higher League"
    if a == 1991:
        return "1991 Latvian SSR Higher League"
    return f"{a} Latvian Higher League"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF: let91.html ... let09.html, let2010.html ... let2026.html; antes de 1991, a
    lethist.html (só as tabelas finais, de 1921 a 1996)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    a = ano_inicio(t)
    if a < 1991:
        return "lethist"
    return f"let{str(a)[-2:]}" if a < 2010 else f"let{a}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesl/{rsssf_nome(t)}.html"
