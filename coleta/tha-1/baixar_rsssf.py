"""Baixa as páginas da RSSSF da liga tailandesa para data/coleta/tha-1/rsssf/: a lista de campeões (thaichamp.html) e
uma página por temporada (thai97.html ... thai09.html, thai2010.html ...; ficam na pasta tablest/ da RSSSF). O nome nem
sempre é o ano em que a temporada termina: thai97 = 1996/97 e thai2020 = 2020/21; a temporada de cada página sai do
título dela (índice rsssf/paginas.json: {arquivo: título}).

Uso: python coleta/tha-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "tha-1" / "rsssf"
BASE = "https://www.rsssf.org/tablest/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("thaichamp.html", "ok" if pegar(BASE + "thaichamp.html", PASTA / "thaichamp.html") else "sem página", flush=True)
    indice = {}
    for ano in range(1996, 2027):
        for nome in (f"thai{ano % 100:02d}.html", f"thai{ano}.html"):
            if (PASTA / nome).exists() or pegar(BASE + nome, PASTA / nome, espera=1.0):
                t = html.unescape(re.sub(r"<[^>]+>", "", (PASTA / nome).read_bytes().decode("latin-1")))
                indice[nome] = next((l.strip() for l in t.split("\n") if l.strip()), "")
                print(ano, nome, indice[nome], flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
