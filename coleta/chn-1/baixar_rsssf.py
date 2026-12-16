"""Baixa as páginas da RSSSF da liga chinesa para data/coleta/chn-1/rsssf/: a lista de campeões (chinachamp.html), a
das tabelas antigas (chinahist.html, 1951 a 1989) e uma página por temporada (china90.html ... china09.html,
china2010.html ...; pasta tablesc/ da RSSSF; as que vierem em UTF-16 são lidas como tal). A temporada de cada página
sai do título dela (índice rsssf/paginas.json: {arquivo: título}).

Uso: python coleta/chn-1/baixar_rsssf.py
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
PASTA = RAIZ / "data" / "coleta" / "chn-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesc/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in ("chinachamp.html", "chinahist.html"):
        print(nome, "ok" if pegar(BASE + nome, PASTA / nome) else "sem página", flush=True)
    indice = {}
    for ano in range(1990, 2027):
        # de 2010 em diante o nome de 4 dígitos
        for nome in ((f"china{ano % 100:02d}.html",) if ano < 2010 else (f"china{ano}.html",)):
            if (PASTA / nome).exists() or pegar(BASE + nome, PASTA / nome, espera=1.0):
                b = (PASTA / nome).read_bytes()
                t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff")
                                         else b.decode("latin-1")))
                indice[nome] = next((l.strip() for l in t.split("\n") if l.strip()), "")
                print(ano, nome, indice[nome], flush=True)
    (PASTA / "paginas.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
