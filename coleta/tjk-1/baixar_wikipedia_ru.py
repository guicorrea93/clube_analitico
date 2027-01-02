"""Baixa da Wikipédia em russo os artigos de temporada ("Чемпионат Таджикистана по футболу <ano>", 1992 a 2026) para
data/coleta/tjk-1/wikipedia/ru/<ano>.txt (texto cru, action=raw; redirecionamento é seguido).

Fonte nova da 1ª revisão dos lotes 4 a 7 (TJK1-004, D-312): a tabela dos artilheiros ("Бомбардиры") de cada
temporada confere o artilheiro com a Wikipédia en e a RSSSF. Consulta de 02/01/2027. O leitor é wiki.artilheiros_ru.

Uso: python coleta/tjk-1/baixar_wikipedia_ru.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "tjk-1" / "wikipedia" / "ru"


def baixar(titulo: str, destino: Path, saltos: int = 3) -> int | None:
    url = "https://ru.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=2.0)
    if b is None:
        return None
    m = re.match(r"\s*#(?:REDIRECT|перенаправление)\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1)
    return len(b)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for ano in range(1992, 2027):
        n = baixar(f"Чемпионат Таджикистана по футболу {ano}", PASTA / f"{ano}.txt")
        print(ano, "404" if n is None else f"{n} bytes", flush=True)
