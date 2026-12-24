"""Baixa as páginas da RSSSF do campeonato de Maurício para data/coleta/mri-1/rsssf/: a lista de campeões
(tablesm/maurichamp.html) e as páginas de temporada que a lista e as próprias páginas ligam (mauri83 ... mauri99, mauri01
... mauri09, mauri2010 ... mauri2027). Não há página de 1935 a 1981/82 nem das temporadas de 1983/84 a 1987/88, 1989/90,
1991/92 (os nomes sem link dão 404, visto em 24/12/2026). A mauri98 (a 1997/98) só tem parte da 1ª fase; a mauri2027 (a
2026/27, em andamento) é baixada, mas fica de fora da coleta.

Uso: python coleta/mri-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "mri-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesm/"
# as páginas ligadas pela lista (algumas páginas antigas não ligam a seguinte: também pelo nome)
PAGINAS = (["mauri83.html", "mauri86.html", "mauri89.html", "mauri91.html"]
           + [f"mauri{a % 100:02d}.html" for a in range(1993, 2000)]
           + [f"mauri{a % 100:02d}.html" for a in range(2001, 2010)]
           + [f"mauri{a}.html" for a in range(2010, 2028) if a != 2022])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "maurichamp.html", PASTA / "maurichamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(mauri\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(mauri\d+\.html)', _txt(x), re.I)) - vistas
