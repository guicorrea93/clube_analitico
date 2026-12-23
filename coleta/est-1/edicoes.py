"""Temporadas do campeonato estoniano (est-1), de 1921 a 2026.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 55 títulos "Republic of Estonia" da RSSSF
(tablese/estchamp.html): 19 do entreguerras e 36 desde 1992.
  1921-1928          o campeonato em mata-mata (A-klass, 1. klass; em 1928, só a final do Liiduklass, TJK x Merkur);
  1929-1936          a liga de ano civil;
  1937/38-1939/40    a liga de outono-primavera (1939/40 completa, com o título do Olümpia Tartu);
  1992               a primavera da independência (os grupos regionais e os torneios do título e do rebaixamento);
  1992/93-1997/98    outono-primavera (de 1994/95 a 1997/98, as duas fases);
  1998               o campeonato de transição de outono;
  1999-2026          a Meistriliiga de ano civil.
Ficam de fora 1941 e 1944 (não disputados), 1942 e 1943 (guerra, oficiosos), a liga da RSS da Estônia (1945-1991), os
torneios de acesso e as barragens com a Esiliiga e 2027.

A chave de cada temporada: "1921" (ano civil) ou "1937/38" (outono-primavera). "1998" (o outono de transição) vem depois
de "1997/98".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "est-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


MATA_MATA = [str(a) for a in range(1921, 1929)]                     # 1921-1928: mata-mata
LIGA_ANTIGA = [str(a) for a in range(1929, 1937)]                    # 1929-1936
OUTONO = [_t(a) for a in range(1937, 1940)]                          # 1937/38-1939/40
MODERNAS = ["1992"] + [_t(a) for a in range(1992, 1998)] + ["1998"] + [str(a) for a in range(1999, 2027)]
TEMPORADAS = MATA_MATA + LIGA_ANTIGA + OUTONO + MODERNAS
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {"1998": "est98b"}
OGOL_DESDE = "1999"   # o ogol tem as edições desde 1990, mas as de antes de 1999 vêm vazias (pesquisa de escopo)
# a Wikipédia em estoniano (datas do mata-mata): o título pelo interlink do artigo em inglês (baixar.py wikiet)


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def janela(t: str) -> tuple[str, str]:
    """Primeiro e último dia possíveis da temporada (para achar data do ogol com o ano errado)."""
    if "/" in t:
        return f"{ano_inicio(t)}-06-15", f"{ano_inicio(t) + 1}-07-31"
    if t == "1998":
        return "1998-06-15", "1998-12-31"
    return f"{t}-01-01", f"{t}-12-31"


def pre_guerra(t: str) -> bool:
    return ano_inicio(t) < 1945


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    if a <= 1923:
        return "Campeonato Estoniano (A-klass)"
    if a <= 1927:
        return "Campeonato Estoniano (1. klass)"
    if a <= 1930:   # (os títulos dos artigos da Wikipédia em estoniano)
        return "Campeonato Estoniano (Liiduklass)"
    if a < 1945:
        return "Campeonato Estoniano"
    return "Meistriliiga"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    if a < 1945:
        return f"{a}–{str(a + 1)[-2:]} Estonian Football Championship" if "/" in t else f"{a} Estonian Football Championship"
    return f"{a}–{str(a + 1)[-2:]} Meistriliiga" if "/" in t else f"{a} Meistriliiga"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF: est92.html (1992), est93.html (1992/93) ... est98.html (1997/98), est98b.html (1998),
    est99.html ... est09.html, est2010.html ... est2026.html; antes de 1992, a esthist.html (só as tabelas finais)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    a = ano_fim(t)
    if a < 1992:
        return "esthist"
    return f"est{str(a)[-2:]}" if a < 2010 else f"est{a}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablese/{rsssf_nome(t)}.html"
