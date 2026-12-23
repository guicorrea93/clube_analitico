"""Baixa as páginas da RSSSF da 1ª divisão de Dominica para data/coleta/dma-1/rsssf/: a lista de campeões
(domichamp.html) e as páginas de temporada que ela liga (domi<ano>.html; fora a copa, domicuphist, e as
femininas, domi-wom*). Depois segue os links de ano anterior/seguinte das páginas de temporada, porque a
lista não liga todas (em 22/12/2026 faltavam domi52, domi2011 e domi2022).

Uso: python coleta/dma-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-concacaf"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "dma-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesd/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = (pegar(BASE + "domichamp.html", PASTA / "domichamp.html") or b"").decode("cp1252", "ignore")
    paginas = {p.split("#")[0] for p in re.findall(r'href="?(domi\d[a-z0-9]*\.html)', t, re.I)}
    feitas: set[str] = set()
    while paginas - feitas:
        for p in sorted(paginas - feitas):
            feitas.add(p)
            dados = pegar(BASE + p, PASTA / p)
            print(p, "ok" if dados else "404", flush=True)
            if dados:
                paginas |= {q.split("#")[0] for q in re.findall(r'href="?(domi\d[a-z0-9]*\.html)',
                                                                dados.decode("cp1252", "ignore"), re.I)}
