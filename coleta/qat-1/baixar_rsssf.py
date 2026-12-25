"""Baixa as páginas da RSSSF da 1ª divisão do Catar para data/coleta/qat-1/rsssf/: a lista de campeões
(qatchamp.html), a de artilheiros (qattops.html, de 1972/73 a 2003/04; pendência de fonte de 25/12/2026) e uma
página por temporada (qat64.html ... qat99.html, qat00.html ..., qat2010.html ...; o
nome é o ano em que a temporada termina; ficam na pasta tablesq/ da RSSSF). Nem todo ano tem página.

Uso: python coleta/qat-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "qat-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesq/"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("qatchamp.html", "ok" if pegar(BASE + "qatchamp.html", PASTA / "qatchamp.html") else "sem página", flush=True)
    print("qattops.html", "ok" if pegar(BASE + "qattops.html", PASTA / "qattops.html") else "sem página", flush=True)
    for fim in range(1964, 2027):
        achou = None
        for nome in (f"qat{fim % 100:02d}.html", f"qat{fim}.html"):
            if pegar(BASE + nome, PASTA / nome, espera=1.0):
                achou = nome
                break
        print(fim, achou or "sem página", flush=True)
