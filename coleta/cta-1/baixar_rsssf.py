"""Baixa as páginas da RSSSF do campeonato da República Centro-Africana para data/coleta/cta-1/rsssf/: a lista de
campeões (tablesc/cafrchamp.html) e as páginas de temporada (cafr81 ... cafr09, cafr2010 ... cafr2025), que a lista e as
próprias páginas ligam. A RSSSF usa o nome de 2 dígitos até 2009 (cafr93, cafr00, cafr09) e o de 4 dígitos de 2010 em
diante (cafr2010); as páginas de 1968 a 1980, 1983, 1985 a 1992 e 1995 a 1998 não existem (só o campeão da lista), nem a
cafr2014 e a cafr2026 (visto em 24/12/2026: 404).

Uso: python coleta/cta-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "cta-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesc/"
# algumas páginas antigas não ligam a seguinte: todas pelo nome (as que não existem dão 404 e ficam de fora)
PAGINAS = ([f"cafr{a % 100:02d}.html" for a in range(1968, 2010)] + [f"cafr{a}.html" for a in range(2010, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "cafrchamp.html", PASTA / "cafrchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(cafr\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(cafr\d+\.html)', _txt(x), re.I)) - vistas
