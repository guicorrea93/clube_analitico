"""Temporadas do campeonato croata (cro-1), de 1992 a 2025/26.

Escopo (Guilherme, 09/12/2026): os 35 títulos da 1ª divisão croata (Prva HNL, desde 2022/23 "SuperSport HNL") da lista
da RSSSF (tablesk/kroachamp.html), desde a independência. Ficam de fora os campeonatos regionais de antes de 1941, os
campeonatos da guerra (Estado Independente da Croácia, 1940/41 a 1943/44, que a RSSSF lista fora da contagem), 1946 e
as ligas da república dentro da Iugoslávia (1945-1991, divisões regionais), e 2026/27 (em andamento).

A chave de cada temporada é o rótulo: "1992" (ano civil, fevereiro a junho, sem rebaixamento) e "1992/93" em diante.
"""
from __future__ import annotations

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "cro-1"
CACHE = RAIZ / "data" / "cache"
TEMPORADAS = ["1992"] + [f"{a}/{str(a + 1)[-2:]}" for a in range(1992, 2026)]
OGOL_DESDE = "1992"
_WIKI = Path(__file__).resolve().parent / "wiki_titulos.json"   # título do artigo da Wikipédia (en) de cada temporada


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def nome_oficial(t: str) -> str:
    return "SuperSport HNL" if ano_inicio(t) >= 2022 else "Prva HNL"


def wiki_titulo(t: str) -> str:
    return json.loads(_WIKI.read_text(encoding="utf-8"))[t]


def rsssf_urls(t: str) -> list[str]:
    """Página da temporada na RSSSF, pelo ano final: 2 dígitos até 2009 (kroa93.html = 1992/93; kroa92.html = 1992), 4
    depois."""
    f = ano_fim(t)
    nome = f"kroa{str(f)[-2:]}" if f <= 2009 else f"kroa{f}"
    return [f"https://www.rsssf.org/tablesk/{nome}.html"]
