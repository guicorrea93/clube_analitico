"""Segunda fonte do campeão e do vice da uru-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada
da Wikipédia em espanhol (data/coleta/uru-2/wikipedia/es_<chave>.txt).

Uso: campeoes() -> {temporada: campeão}; vices() -> {temporada: vice}; python coleta/uru-2/campeoes_wiki.py (lista)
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


def _celula(c: str) -> str:
    """Texto do 1º link da célula da tabela ("[[Central Español Fútbol Club|Central]]" em negrito -> "Central")."""
    c = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|<ref.*$", "", c)
    links = re.findall(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", c)
    return (links[0] if links else re.sub(r"[\[\]{}'|]", " ", c)).strip()


def lista() -> dict[str, tuple[str, str]]:
    """{temporada: (campeão, subcampeão)} da tabela "Temporada | Equipos | Campeón | Subcampeón ..." do artigo da Segunda
    División Profesional (es_geral.txt): segunda fonte do vice das edições sem página de temporada (URU2-002)."""
    arq = PASTA_DADOS / "wikipedia" / "es_geral.txt"
    if not arq.exists():
        return {}
    saida: dict[str, tuple[str, str]] = {}
    for bloco in arq.read_text(encoding="utf-8").split("\n|-"):
        cels = [c.split("|", 1)[1] if c.lstrip().startswith("align") else c
                for c in re.split(r"\n\|(?!\})", "\n" + bloco.strip("\n"))[1:]]
        if len(cels) < 4:
            continue
        m = re.search(r"\[\[Campeonato Uruguayo de Segunda División (\d{4})(?:-(\d{2}))?\|", cels[0])
        if not m:
            continue
        t = m.group(1) + (f"/{m.group(2)}" if m.group(2) else "")
        saida[t] = (_celula(cels[2]), _celula(cels[3]))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    c, v = campeoes(), vices()
    for e in EDICOES:
        print(f"{e.temporada:8s} {c.get(e.temporada, '-'):35s} {v.get(e.temporada, '-')}")
