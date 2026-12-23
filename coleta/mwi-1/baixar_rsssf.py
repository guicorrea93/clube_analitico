"""Baixa as páginas da RSSSF do campeonato nacional do Malawi para data/coleta/mwi-1/rsssf/: a lista de campeões
(tablesm/malawchamp.html; o nome não é "malawichamp") e as páginas de temporada da era nacional (malaw83 ... malaw87,
malaw92, malaw96 ... malaw99, malaw00 ... malaw09, malaw2011 ... malaw2026, com a malaw2015a, que é a temporada de 2015:
a malaw2015 é a de 2014). As páginas que não existem (malaw88 a malaw91, malaw93 a malaw95, malaw2010, malaw2021)
voltam 404. A malaw2026 (em andamento) é baixada, mas fica de fora da coleta; as páginas da era colonial e dos regionais
de Blantyre (malaw42, malaw48 a malaw82) também ficam de fora (decisão do Guilherme, 23/12/2026) e não são baixadas.

Uso: python coleta/mwi-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "mwi-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesm/"
# a lista não liga todas as páginas de temporada: todas pelo nome
PAGINAS = (["malawchamp.html"] + [f"malaw{a % 100:02d}.html" for a in list(range(1983, 2000)) + list(range(2000, 2010))]
           + [f"malaw{a}.html" for a in range(2010, 2027)] + ["malaw2015a.html"])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for p in PAGINAS:
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
