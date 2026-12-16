"""Segunda fonte do campeão e do vice do 3º nível argentino (arg-3): a ficha das páginas da Wikipédia em espanhol que a
coleta baixou (data/coleta/arg-3/wikipedia/: 2012-13 e 2026). Nos outros anos a lista de campeões da RSSSF é a única fonte
(a Wikipédia em inglês não tem lista do 3º nível; a em espanhol, só a partir de 1986/87, a ver depois).

Uso: campeoes() -> {temporada: campeão}; vices() -> {temporada: vice}; sem_campeao() -> {temporada: motivo}
"""
from __future__ import annotations

import re
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "arg-3" / "wikipedia"


def _ficha(chave: str, campo: str) -> str:
    arq = PASTA / f"es_{chave}.txt"
    if not arq.exists():
        return ""
    m = re.search(rf"^\|\s*{campo}\s*=\s*(.+)$", arq.read_text(encoding="utf-8"), re.M)
    if not m:
        return ""
    v = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", m.group(1))
    return re.sub(r"\{\{[^}]*\}\}|<[^>]+>|'''?", "", v).strip()


def campeoes() -> dict[str, str]:
    return {t: c for t, k in (("2012/13", "2012-13"), ("2026", "2026")) if (c := _ficha(k, "campeón"))}


def vices() -> dict[str, str]:
    return {t: c for t, k in (("2012/13", "2012-13"), ("2026", "2026")) if (c := _ficha(k, "subcampeón"))}


def sem_campeao() -> dict[str, str]:
    return {}
