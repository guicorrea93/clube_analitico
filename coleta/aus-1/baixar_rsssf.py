"""Baixa as páginas da RSSSF da liga australiana para data/coleta/aus-1/rsssf/: a lista de campeões (auschamp.html) e
uma página por temporada, que usa os dois jeitos de nome (aus1977.html ... aus1985.html, aus87.html, aus89.html,
aus06.html ... aus09.html, aus2010.html ...; pasta tablesa/ da RSSSF). Tenta os dois nomes de cada ano; a temporada de
cada página sai do título dela (índice rsssf/paginas.json: {arquivo: título}).

Uso: python coleta/aus-1/baixar_rsssf.py
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "aus-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesa/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("auschamp.html", "ok" if pegar(BASE + "auschamp.html", PASTA / "auschamp.html") else "sem página", flush=True)
    indice = {}
    for ano in range(1977, 2027):
        for nome in (f"aus{ano % 100:02d}.html", f"aus{ano}.html"):
            if (PASTA / nome).exists() or pegar(BASE + nome, PASTA / nome, espera=1.0):
                t = html.unescape(re.sub(r"<[^>]+>", "", (PASTA / nome).read_bytes().decode("latin-1")))
                indice[nome] = next((l.strip() for l in t.split("\n") if l.strip()), "")
                print(ano, nome, indice[nome], flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
