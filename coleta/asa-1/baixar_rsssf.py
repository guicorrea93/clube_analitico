"""Baixa as páginas da RSSSF da Samoa Americana para data/coleta/asa-1/rsssf/ (lista de campeões e páginas por temporada).
Não existem páginas para 1976-1996, 1998, 1999, 2001 e 2026 (as que faltam voltam 404 e ficam de fora); amsamoa07a é a
página da Konica FC National League 2007 (amsamoa07 é a da liga de 2006/07). Não baixa de novo o que já tem.

Uso: python coleta/asa-1/baixar_rsssf.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "asa-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesa/"
PAGINAS = (["amsamoachamp.html", "amsamoacuphist.html", "amsamoafound.html", "amsamoa97.html", "amsamoa99.html"]
           + [f"amsamoa{a:02d}.html" for a in range(0, 10)] + ["amsamoa07a.html"]
           + [f"amsamoa{a}.html" for a in range(2010, 2027)])


def main() -> None:
    for p in PAGINAS:
        b = pegar(BASE + p, DEST / p, espera=2.0)
        print(p, "-" if b is None else len(b), flush=True)


if __name__ == "__main__":
    main()
