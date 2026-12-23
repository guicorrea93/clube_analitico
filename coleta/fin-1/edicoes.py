"""Temporadas do campeonato finlandês (fin-1), de 1908 a 2026.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 117 títulos da lista de campeões da RSSSF
(tablesf/finchamp.html), um por ano, de 1908 a 2026 (1914 e 1943 não foram disputados). De 1908 a 1929 (sem 1914) o
campeonato foi em mata-mata (Mestaruuskilpailu): todas as rodadas, inclusive as preliminares regionais, pela Wikipédia em
finlandês (que tem as datas), conferidas com a RSSSF (semifinais e final). A liga (Mestaruussarja) começa em 1930. 1940 e
1942: o título em copa (todas as rodadas). Chaves "1941" (a liga 1940/41, abandonada, tabela declarada final) e "1944" (a
liga 1943/44, com o desempate; os jogos anulados do MKV e do TPV ficam fora). 1945, 1946 e 1947: a liga interna da SPL do
ano como 1ª fase e a fase final SPL x TUL que deu o título (o campeão finlandês é o da fase final; o campeão interno da SPL
fica na observação). 1948: só a temporada de outono. Desde 1990, Futisliiga e Veikkausliiga. Ficam de fora os grupos de
acesso e rebaixamento de 1979 a 1983 (misturavam a 1ª e a 2ª divisão: barragem), as barragens e 2027 (no ogol,
"2026/27").

A chave de cada temporada: "1908" (ano civil).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "fin-1"
CACHE = RAIZ / "data" / "cache"

TEMPORADAS = [str(a) for a in range(1908, 2027) if a not in (1914, 1943)]
# título em mata-mata: a era de copa (1908-1929) e as copas de guerra (1940 e 1942)
COPA = [str(a) for a in range(1908, 1930) if a != 1914] + ["1940", "1942"]
# a liga interna da SPL como 1ª fase e a fase final SPL x TUL (1945: a copa) que deu o título
FASE_FINAL = ["1945", "1946", "1947"]
LIGA = [t for t in TEMPORADAS if t not in COPA and t not in FASE_FINAL]
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
OGOL_COMPETICAO = "liga-finlandesa"
# o ogol só tem os jogos de 1991, 1992, 2000, 2001 e desde 2003 (as outras edições vêm vazias; pesquisa de escopo)
OGOL_COM_JOGOS = {"1991", "1992", "2000", "2001"} | {str(a) for a in range(2003, 2027)}
# páginas de temporada da RSSSF: fin93.html ... fin09.html, fin2010.html ... fin2025.html (não há fin91, fin92 nem fin2026)
RSSSF_DESDE, RSSSF_ATE = 1993, 2025


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4])


def pais_liga(t: str) -> str:
    return "Finlândia"


def nome_oficial(t: str) -> str:
    """Mestaruuskilpailu (o campeonato em copa) até 1929 e em 1940 e 1942; Mestaruussarja de 1930 a 1989 (1945 a 1947: a
    fase final SPL x TUL); Futisliiga em 1990 e 1991; Veikkausliiga desde 1992."""
    a = ano_inicio(t)
    if t in COPA:
        return "Mestaruuskilpailu (campeonato em copa)"
    if t in FASE_FINAL:
        return "Mestaruussarja e fase final SPL x TUL"
    if a >= 1992:
        return "Veikkausliiga"
    return "Futisliiga" if a >= 1990 else "Mestaruussarja"


def wiki_titulo(t: str) -> str:
    """O artigo da temporada na Wikipédia em inglês: "1930 Mestaruussarja" a "1989 Mestaruussarja" (de 1930 a 1944 o
    título redireciona para "... – Finnish League Championship"), "1990 Futisliiga", "1991 Futisliiga" e "1992 Veikkausliiga"
    a "2026 Veikkausliiga". A era de copa não tem artigo com os jogos (só textos curtos de 1908 a 1910 e 1929)."""
    a = ano_inicio(t)
    if t in COPA and t not in ("1940", "1942"):
        return ""
    if a >= 1992:
        return f"{a} Veikkausliiga"
    if a >= 1990:
        return f"{a} Futisliiga"
    return f"{a} Mestaruussarja"


# os artigos da Wikipédia em finlandês que trazem os jogos que a inglesa não tem: temporada -> [títulos]
WIKI_FI: dict[str, list[str]] = {t: [f"Jalkapallon suomenmestaruuskilpailut {t}"] for t in COPA if t != "1940"}
WIKI_FI["1940"] = ["Jalkapallon cup-kilpailu 1940"]
WIKI_FI["1945"] = ["Jalkapallon Mestaruussarjan karsintasarja 1945", "Jalkapallon suomenmestaruuskilpailut 1945"]
WIKI_FI["1946"] = ["Jalkapallon Mestaruussarjan kausi 1945–1946", "Jalkapallon suomenmestaruuskilpailut 1946"]
WIKI_FI["1947"] = ["Jalkapallon Mestaruussarjan kausi 1946–1947", "Jalkapallon suomenmestaruuskilpailut 1947"]


def rsssf_nome(t: str) -> str | None:
    """A página da temporada na RSSSF: fin93.html ... fin99.html, fin00.html ... fin09.html, fin2010.html ... fin2025.html;
    antes de 1993 e em 2026, nenhuma (as tabelas vêm da finhist.html, até 2019)."""
    a = ano_inicio(t)
    if not RSSSF_DESDE <= a <= RSSSF_ATE:
        return None
    return f"fin{str(a)[-2:]}" if a < 2010 else f"fin{a}"


def rsssf_url(t: str) -> str | None:
    n = rsssf_nome(t)
    return f"https://www.rsssf.org/tablesf/{n}.html" if n else None
