"""Temporadas do campeonato das Ilhas Faroé (fro-1), de 1942 a 2026.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 84 títulos da lista da RSSSF (tablesf/farchamp.html), um por
ano, de 1942 a 2026 (1944 não foi disputado, por falta de bolas na ocupação britânica: a edição vazia do ogol não entra;
a temporada de 2026, de março a outubro, já acabou). De 1942 a 1946, o torneio inteiro: as fases regionais (Eystan,
Sunnan, Vestan e Miðjan, em grupo ou em ida e volta), a inter-regional e a nacional (semifinal e final, com o jogo extra
de 1943), pela farhist.html da RSSSF. De 1947 a 2026, a liga (Meistaradeildin até 1975, 1. deild de 1976 a 2004,
Formuladeildin, Vodafonedeildin, Effodeildin e Betrideildin de 2005 a 2025 e de novo Meistaradeildin em 2026). Ficam de fora as barragens entre o 9º da 1ª e o
2º da 2ª divisão (1995 a 2005) e 2027.

A chave de cada temporada: "1942" (ano civil).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "fro-1"
CACHE = RAIZ / "data" / "cache"

TORNEIO = ["1942", "1943", "1945", "1946"]   # mata-mata e grupos regionais (só a farhist da RSSSF)
TEMPORADAS = TORNEIO + [str(a) for a in range(1947, 2027)]
SEM_JOGOS: set = set()
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {}
OGOL_COMPETICAO = "liga-ilhas-faroe"
# o ogol só tem todos os jogos desde 2005 (antes, as edições vêm vazias ou com poucos jogos)
OGOL_COM_JOGOS = {str(a) for a in range(2005, 2028)}
RSSSF_DESDE = 1947   # páginas de temporada (far47.html ... far09.html, far2010.html ...); antes, só a farhist.html


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4])


def pais_liga(t: str) -> str:
    return "Ilhas Faroé"


def nome_oficial(t: str) -> str:
    """Meistaradeildin até 1975; 1. deild de 1976 a 2004; desde 2005, os nomes de patrocínio das páginas de temporada da
    RSSSF (far08.html: Formuladeildin; far09.html a far2011.html: Vodafonedeildin; far2012.html a far2017.html:
    Effodeildin; far2018.html em diante: Betrideildin), os mesmos do artigo da liga na Wikipédia. Em 2026, o nome voltou
    a ser Meistaradeildin (Wikipédia: "since 2026 Meistaradeildin menn"; a far2026.html ainda escreve Betrideildin)."""
    a = ano_inicio(t)
    if a >= 2026:
        return "Meistaradeildin"
    if a >= 2018:
        return "Betrideildin"
    if a >= 2012:
        return "Effodeildin"
    if a >= 2009:
        return "Vodafonedeildin"
    if a >= 2005:
        return "Formuladeildin"
    return "1. deild" if a >= 1976 else "Meistaradeildin"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    return (f"{a} Faroe Islands Premier League" if a >= 2005 else f"{a} 1. deild" if a >= 1976 else
            f"{a} Meistaradeildin")


def rsssf_nome(t: str) -> str | None:
    """A página da temporada na RSSSF: far47.html ... far99.html, far00.html ... far09.html, far2010.html ...; antes de
    1947, nenhuma (os jogos de 1942 a 1946 estão na farhist.html)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    a = ano_inicio(t)
    if a < RSSSF_DESDE:
        return None
    return f"far{str(a)[-2:]}" if a < 2010 else f"far{a}"


def rsssf_url(t: str) -> str | None:
    n = rsssf_nome(t)
    return f"https://www.rsssf.org/tablesf/{n}.html" if n else None
