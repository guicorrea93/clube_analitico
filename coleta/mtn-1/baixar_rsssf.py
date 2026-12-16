"""Baixa as páginas da RSSSF do campeonato nacional da Mauritânia para data/coleta/mtn-1/rsssf/: a lista de campeões
(tablesm/maurchamp.html; a "maurichamp" é a de Maurício) e as páginas de temporada que ela liga (maur74, maur89 ... maur09,
maur2010 ... maur2027, maurcup98). A maur74 (fase por regiões, sem campeão conhecido) e a maur2027 (2026/27, em
andamento) ficam de fora da coleta, mas são baixadas.

Uso: python coleta/mtn-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "mtn-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesm/"
FORA: set[str] = set()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "maurchamp.html", PASTA / "maurchamp.html") or b"").decode("cp1252", "ignore")
    paginas = set(re.findall(r'href="?(maur(?:cup)?\d+\.html)', t, re.I)) - FORA
    for p in sorted(paginas):
        ok = pegar(BASE + p, PASTA / p)
        print(p, "ok" if ok else "404", flush=True)
