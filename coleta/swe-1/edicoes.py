"""Temporadas do campeonato sueco (swe-1), de 1896 a 2026.

Escopo (Guilherme, 16/12/2026, opção A): os 126 títulos que a federação (SvFF) reconhece, os da lista da RSSSF
(tablesz/zwedchamp.html):
  1896-1925            Svenska Mästerskapet, a copa que dava o título (30 edições de mata-mata, como as finais alemãs
                       no ger-1);
  1924/25-1929/30      Allsvenskan sem título (as 6 edições não oficiais: de 1926 a 1930 não houve campeão sueco);
  1930/31-1957/58      Allsvenskan de outono-primavera (1957/58 de um ano e meio, em três turnos);
  1959-2026            Allsvenskan de ano civil (play-off do título de 1982 a 1990; Mästerskapsserien em 1991 e 1992).
Ficam de fora a Svenska Serien (1910-1924, liga sem título), a Kvalsvenskan de 1991 e 1992 (grupo com a 2ª divisão) e
2027 (em andamento).

A chave de cada temporada: "1896" (copa), "1924/25" (Allsvenskan de outono-primavera), "1959" (ano civil). Os anos da
copa (até 1925) e os da Allsvenskan de ano civil (desde 1959) não se cruzam.
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "swe-1"
CACHE = RAIZ / "data" / "cache"

COPA = [str(a) for a in range(1896, 1926)]
NAO_OFICIAIS = [f"{a}/{str(a + 1)[-2:]}" for a in range(1924, 1930)]          # 1924/25 a 1929/30
OUTONO = [f"{a}/{str(a + 1)[-2:]}" for a in range(1924, 1958)]                 # 1924/25 a 1957/58
CIVIL = [str(a) for a in range(1959, 2027)]                                     # 1959 a 2026
TEMPORADAS = sorted(COPA + OUTONO, key=lambda t: (int(t[:4]), "/" in t)) + CIVIL
OGOL_DESDE = "1939/40"   # antes, a página da edição no ogol vem sem jogos: base pela matriz da Wikipédia
PLAYOFF = [str(a) for a in range(1982, 1991)]           # título num play-off depois da liga
MASTERSKAPSSERIEN = ["1991", "1992"]                    # título no grupo final


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def copa(t: str) -> bool:
    return t in COPA


def ogol_rotulo(t: str) -> str:
    """O ogol rotula pelo ano final: "1940" = 1939/40, "1958" = 1957/58."""
    return str(ano_fim(t))


def nome_oficial(t: str) -> str:
    if copa(t):
        return "Svenska Mästerskapet"
    if t in MASTERSKAPSSERIEN:
        return "Allsvenskan e Mästerskapsserien"
    return "Allsvenskan"


def wiki_titulo(t: str) -> str:
    """Artigo da Wikipédia em inglês (só a Allsvenskan; a copa só tem o de 1896)."""
    a = ano_inicio(t)
    return f"{a}–{str(a + 1)[-2:]} Allsvenskan" if "/" in t else f"{a} Allsvenskan"


def wiki_sv_titulo(t: str) -> str:
    """Artigo da Wikipédia em sueco da copa (rodadas, placares e datas)."""
    return f"Svenska mästerskapet i fotboll {t}"


def rsssf_urls(t: str) -> list[str]:
    """Página da temporada na RSSSF desde 1998 (zwed98.html ... zwed09.html, zwed2010.html ...); antes, só as tabelas
    finais de zwedhist.html."""
    if copa(t) or "/" in t or ano_inicio(t) < 1998:
        return []
    a = ano_inicio(t)
    return [f"https://www.rsssf.org/tablesz/zwed{str(a)[-2:] if a < 2010 else a}.html"]
