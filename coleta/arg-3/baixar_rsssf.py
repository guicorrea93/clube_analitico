"""Baixa da RSSSF as páginas do 3º nível argentino para data/coleta/arg-3/rsssf/: a lista de campeões (arg3champ.html), as
tabelas de 1937-1969 (arg3hist.html) e as páginas anuais de 1986/87 a 2009/10 (arg3-87 ... arg3-99, arg3-00 ... arg3-09,
arg3-2010). De 2010/11 em diante o 3º nível está nas páginas anuais da 1ª divisão, já baixadas pela arg-1
(data/coleta/arg-1/rsssf/, só leitura).

Uso: python coleta/arg-3/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "arg-3" / "rsssf"
URL = "https://www.rsssf.org/tablesa/{}.html"
PAGINAS = (["arg3champ", "arg3hist"] + [f"arg3-{a % 100:02d}" for a in range(1987, 2010)] + ["arg3-2010"])

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for p in PAGINAS:
        b = pegar(URL.format(p), PASTA / f"{p}.html")
        print(f"{p}:{'404' if b is None else len(b)}", end="  ", flush=True)
    print()
