"""Baixa as páginas da RSSSF da liga malaia para data/coleta/mas-1/rsssf/: a lista de campeões (malaychamp.html) e uma
página por temporada (malay82.html ... malay09.html, malay2010.html ...; ficam na pasta tablesm/ da RSSSF). O nome nem
sempre é o ano em que a temporada termina: a temporada de cada página sai do título dela (índice rsssf/paginas.json:
{arquivo: título}).

Uso: python coleta/mas-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "mas-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesm/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("malaychamp.html", "ok" if pegar(BASE + "malaychamp.html", PASTA / "malaychamp.html") else "sem página", flush=True)
    indice = {}
    for ano in range(1982, 2027):
        # de 2010 em diante só o nome de 4 dígitos (malay21 ... malay26 são da Malaya Cup dos anos 1920)
        for nome in ((f"malay{ano % 100:02d}.html",) if ano < 2010 else (f"malay{ano}.html",)):
            if (PASTA / nome).exists() or pegar(BASE + nome, PASTA / nome, espera=1.0):
                t = html.unescape(re.sub(r"<[^>]+>", "", (PASTA / nome).read_bytes().decode("latin-1")))
                indice[nome] = next((l.strip() for l in t.split("\n") if l.strip()), "")
                print(ano, nome, indice[nome], flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
