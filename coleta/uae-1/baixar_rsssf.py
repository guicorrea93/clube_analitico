"""Baixa as páginas da RSSSF da 1ª divisão dos Emirados Árabes Unidos para data/coleta/uae-1/rsssf/: a lista de campeões
(uaechamp.html) e uma página por temporada (uae74.html ... uae99.html, uae00.html ... uae09.html, uae2010.html ...; o
nome é o ano em que a temporada termina; ficam na pasta tablesu/ da RSSSF). Nem todo ano tem página, e as dos anos
1970-1990 trazem pouco além do campeão.

Uso: python coleta/uae-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "uae-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesu/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("uaechamp.html", "ok" if pegar(BASE + "uaechamp.html", PASTA / "uaechamp.html") else "sem página", flush=True)
    for fim in range(1974, 2027):
        achou = None
        for nome in (f"uae{fim % 100:02d}.html", f"uae{fim}.html"):
            if pegar(BASE + nome, PASTA / nome, espera=1.0):
                achou = nome
                break
        print(fim, achou or "sem página", flush=True)
