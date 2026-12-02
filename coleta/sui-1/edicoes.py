"""Temporadas do campeonato suíço (sui-1), de 1898/99 a 2025/26.

Escopo (Guilherme, 27/11/2026): os 127 títulos que a federação reconhece, os mesmos da lista da RSSSF (zwitchamp.html).
Ficam de fora 1897/98 (não oficial), 1922/23 (o título não foi dado: o FC Bern usou um jogador irregular na fase regional)
e 2026/27 (em andamento). De 1987/88 a 2002/03, o grupo de acesso e rebaixamento com clubes da 2ª divisão fica de fora.

Eras:
  1898/99-1932/33  grupos regionais (Leste, Centro, Oeste) e final ou grupo final entre os campeões;
  1933/34 em diante liga nacional (Nationalliga, Nationalliga A, Super League), com grupos em algumas épocas.

A chave de cada temporada é o rótulo ("1898/99").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "sui-1"
CACHE = RAIZ / "data" / "cache"
TEMPORADAS = [f"{a}/{str(a + 1)[-2:]}" for a in range(1898, 2026) if a != 1922]
OGOL_DESDE = "1933/34"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    return "Serie A" if a <= 1930 else "Nationalliga" if a <= 1943 else "Nationalliga A" if a <= 2002 else "Super League"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    par = f"{a}–{str(a + 1)[-2:] if (a + 1) % 100 else a + 1}"
    if a <= 1930:
        return f"{par} Swiss Serie A"
    if a <= 1943:
        return f"{par} Nationalliga"
    if a == 2000:
        return f"{par} Swiss Football League"
    if a <= 2002:
        return f"{par} Nationalliga A"
    return f"{par} Swiss Super League"


def rsssf_urls(t: str) -> list[str]:
    """Página da temporada na RSSSF, pelo ano final: 4 dígitos até 1920 (zwit1899.html = 1898/99), 2 dígitos de 1921 a
    2009 (zwit21.html = 1920/21), 4 dígitos depois (zwit2010.html = 2009/10)."""
    f = ano_fim(t)
    nome = f"zwit{f}" if f <= 1920 or f >= 2010 else f"zwit{str(f)[-2:]}"
    return [f"https://www.rsssf.org/tablesz/{nome}.html"]
