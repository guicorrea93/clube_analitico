"""Baixa as páginas da RSSSF da 1ª divisão do Irã para data/coleta/irn-1/rsssf/: a lista de campeões
(iranchamp.html) e uma página por temporada (iran71.html ... iran99.html, iran00.html ..., iran2010.html ...; o
nome é o ano em que a temporada termina; ficam na pasta tablesi/ da RSSSF). Nem todo ano tem página.

Uso: python coleta/irn-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "irn-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesi/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("iranchamp.html", "ok" if pegar(BASE + "iranchamp.html", PASTA / "iranchamp.html") else "sem página", flush=True)
    for fim in range(1971, 2027):
        achou = None
        for nome in (f"iran{fim % 100:02d}.html", f"iran{fim}.html"):
            if pegar(BASE + nome, PASTA / nome, espera=1.0):
                achou = nome
                break
        print(fim, achou or "sem página", flush=True)
