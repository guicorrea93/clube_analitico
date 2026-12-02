"""Temporadas do campeonato austríaco (aut-1), de 1911/12 a 2025/26.

Escopo (Guilherme, 02/12/2026): os 114 títulos da lista da RSSSF (oostchamp.html), que são os que a federação (ÖFB)
reconhece. Ficam de fora os torneios de antes de 1911, os campeonatos amadores paralelos (VAFÖ, 1928-1934), 1944/45
(interrompida, sem campeão), 2026/27 (em andamento) e os play-offs de acesso contra a 2ª divisão. O play-off europeu da
Bundesliga (desde 2018/19) entra.

Eras:
  1911/12-1937/38  campeonato de Viena (Erste Klasse, I. Liga, Nationalliga), que valia como nacional;
  1938/39-1943/44  Gauliga Ostmark (período alemão);
  1945/46 em diante liga nacional (só Viena até 1948/49), Staatsliga, Nationalliga, Bundesliga.

A chave de cada temporada é o rótulo ("1911/12").
"""
from __future__ import annotations

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "aut-1"
CACHE = RAIZ / "data" / "cache"
TEMPORADAS = [f"{a}/{str(a + 1)[-2:]}" for a in range(1911, 2026) if a != 1944]
OGOL_DESDE = "1911/12"
# título do artigo da Wikipédia (en) de cada temporada (o nome da liga mudou muitas vezes), achado pela API
_WIKI = Path(__file__).resolve().parent / "wiki_titulos.json"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    if a <= 1923:
        return "Erste Klasse"
    if a <= 1937:
        return "I. Liga" if a <= 1936 else "Nationalliga"
    if a <= 1943:
        return "Gauliga Ostmark"
    if a <= 1948:
        return "Liga"
    if a <= 1964:
        return "Staatsliga A"
    if a <= 1973:
        return "Nationalliga"
    return "Bundesliga"


def wiki_titulo(t: str) -> str:
    return json.loads(_WIKI.read_text(encoding="utf-8"))[t]


def rsssf_urls(t: str) -> list[str]:
    """Página da temporada na RSSSF, pelo ano final: 2 dígitos até 2009 (oost12.html = 1911/12), 4 depois."""
    f = ano_fim(t)
    nome = f"oost{str(f)[-2:]}" if f <= 2009 else f"oost{f}"
    return [f"https://www.rsssf.org/tableso/{nome}.html"]
