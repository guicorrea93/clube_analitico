"""Baixa as páginas da RSSSF da Nova Zelândia com a Chatham Cup para data/coleta/nzl-copa/rsssf/: a lista de finais
(nzcuphist.html) e as páginas por temporada, que trazem a copa depois da liga (nz1923 ... nz1949, nz50 ... nz99, nz00 ...
nz09, nz2010 ... nz2025; nz2021a é a copa de 2021/22). As que já estão em data/coleta/nzl-1/rsssf/ são copiadas de lá.
Não baixa de novo o que já tem.

Uso: python coleta/nzl-copa/baixar_rsssf.py
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta"
DEST = DADOS / "nzl-copa" / "rsssf"
LIGA = DADOS / "nzl-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesn/"
SEM_EDICAO = {1937, 1941, 1942, 1943, 1944, 2020}


def paginas() -> list[str]:
    out = ["nzcuphist.html"]
    for a in range(1923, 2026):
        if a in SEM_EDICAO:
            continue
        out.append(f"nz{a}.html" if a < 1950 or a >= 2010 else f"nz{a % 100:02d}.html")
    return out + ["nz2021a.html"]


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for p in paginas():
        if not (DEST / p).exists() and (LIGA / p).exists():
            shutil.copy2(LIGA / p, DEST / p)
        b = pegar(BASE + p, DEST / p, espera=2.0)
        print(p, "-" if b is None else len(b), flush=True)


if __name__ == "__main__":
    main()
