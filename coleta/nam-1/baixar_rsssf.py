"""Baixa as páginas da RSSSF do campeonato da Namíbia para data/coleta/nam-1/rsssf/: a lista de campeões
(tablesn/namichamp.html) e as páginas de temporada (nami76 ... nami99, nami00 ... nami09, nami2010 ... nami2026), que a
lista e as próprias páginas ligam. Não existem a nami97 (1997, "not held"), a nami01 / nami2001 (não houve 2000/01) nem a
nami2027 (visto em 23/12/2026). As páginas de antes de 1985 (ligas regionais e taças) e as de 2016/17, 2019/20,
2020/21 e 2021/22 (não disputadas; a nami2021 é a liga de transição de 2021) são baixadas, mas ficam de fora da coleta
(decisão do Guilherme, 23/12/2026).

Uso: python coleta/nam-1/baixar_rsssf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "nam-1" / "rsssf"
BASE = "https://www.rsssf.org/tablesn/"
# a lista liga as páginas de temporada, mas nem todas as páginas ligam a seguinte: as da coleta pelo nome
PAGINAS = ([f"nami{a % 100:02d}.html" for a in list(range(1985, 1997)) + [1998, 1999, 2000] + list(range(2002, 2010))]
           + [f"nami{a}.html" for a in range(2010, 2027)])


def _txt(b: bytes) -> str:
    return b.decode("utf-16", "ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("cp1252", "ignore")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = _txt(pegar(BASE + "namichamp.html", PASTA / "namichamp.html") or b"")
    vistas: set[str] = set()
    fila = set(PAGINAS) | set(re.findall(r'href="?(nami\d+\.html)', t, re.I))
    while fila:
        p = fila.pop()
        vistas.add(p)
        x = pegar(BASE + p, PASTA / p)
        print(p, "ok" if x else "404", flush=True)
        if x:
            fila |= set(re.findall(r'href="?(nami\d+\.html)', _txt(x), re.I)) - vistas
