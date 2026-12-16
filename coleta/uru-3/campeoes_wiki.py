"""Segunda fonte do campeão do 3º nível uruguaio (uru-3): por ora nenhuma (as listas da RSSSF, uru3champ.html e
uruexchamp.html, são a fonte do campeão; a Wikipédia em espanhol não foi baixada para o 3º nível). Mantém a interface da
uru-2 para o importar.

Uso: campeoes() -> {temporada: campeão}; vices() -> {temporada: vice}; lista() -> {temporada: (campeão, vice)}
"""
from __future__ import annotations


def campeoes() -> dict[str, str]:
    return {}


def vices() -> dict[str, str]:
    return {}


def lista() -> dict[str, tuple[str, str]]:
    return {}
