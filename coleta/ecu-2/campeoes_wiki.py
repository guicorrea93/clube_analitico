"""Segunda fonte do campeão e do vice da ecu-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada
da Wikipédia em espanhol (data/coleta/ecu-2/wikipedia/es_<chave>.txt).

Uso: campeoes() -> {temporada: campeão}; vices() -> {temporada: vice}; python coleta/ecu-2/campeoes_wiki.py (lista)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from edicoes import EDICOES, PASTA_DADOS  # noqa: E402


def _ficha(chave: str, campo: str) -> str:
    arq = PASTA_DADOS / "wikipedia" / f"es_{chave}.txt"
    if not arq.exists():
        return ""
    t = arq.read_text(encoding="utf-8")
    m = re.search(rf"^\|\s*{campo}\s*=\s*(.*)$", t, re.M | re.I)
    if not m:
        return ""
    v = re.sub(r"\{\{\s*AUF\s*\|([^}|]+)[^}]*\}\}", r"[[\1]]", m.group(1))   # uru-2: "{{AUF|Albion}}"
    v = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]", " ", v)   # ecu-2: escudo na ficha ("[[Archivo:...|20px]]")
    v = re.sub(r"\{\{bandera\|[^}]*\}\}|<ref.*?(</ref>|/>)|<[^>]+>|\(.*?\)", " ", v)
    links = re.findall(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", v)
    return (links[0] if links else re.sub(r"[\[\]{}'|]", " ", v)).strip()


def _chave(temporada: str) -> str:
    return temporada.replace("/", "-")


def campeoes() -> dict[str, str]:
    return {e.temporada: c for e in EDICOES if (c := _ficha(_chave(e.temporada), "campeón") or _ficha(_chave(e.temporada), "primero"))}


def vices() -> dict[str, str]:
    saida = {}
    for e in EDICOES:
        v = _ficha(_chave(e.temporada), "subcampeón") or _ficha(_chave(e.temporada), "segundo")
        if v:
            saida[e.temporada] = v
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    c, v = campeoes(), vices()
    for e in EDICOES:
        print(f"{e.temporada:8s} {c.get(e.temporada, '-'):35s} {v.get(e.temporada, '-')}")
