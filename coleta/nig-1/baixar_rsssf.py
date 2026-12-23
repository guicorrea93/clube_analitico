"""Baixa as páginas da RSSSF do campeonato nacional do Níger para data/coleta/nig-1/rsssf/: a lista de campeões
(tablesn/nigerchamp.html) e as páginas de temporada que ela liga (niger88, 89, 91 a 94, 96, 98, 99, niger00 a niger09 e
niger2010 a niger2027). Não há página para 1966 a 1987, 1990, 1995 e 1997 (os nomes testados dão 404, ou só a final da
copa: niger80, niger81). A niger00 (2000) e a niger02 (2002, cancelado) só têm texto; a niger2027 (2026/27, em
andamento) é baixada, mas fica de fora da coleta (decisão do Guilherme, 23/12/2026).

Uso: python coleta/nig-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "nig-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesn/"
# as páginas que a lista liga (e as que as páginas ligam entre si); "nigerchamp" e "nigercup" ficam de fora da fila
PAGINAS = (["niger88.html", "niger89.html", "niger91.html", "niger92.html", "niger93.html", "niger94.html",
            "niger96.html", "niger98.html", "niger99.html"] + [f"niger{a % 100:02d}.html" for a in range(2000, 2010)]
           + [f"niger{a}.html" for a in range(2010, 2028)])
_LINK = r'href="?(niger(?:\d{2}|\d{4})\.html)'


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "nigerchamp.html", PASTA / "nigerchamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(_LINK, t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            # (só as páginas de temporada da 1ª divisão: niger80 e niger81, ligadas por algumas páginas, são da copa)
            fila |= {q for q in re.findall(_LINK, _txt(x), re.I) if q in PAGINAS} - vistas
