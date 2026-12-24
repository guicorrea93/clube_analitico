"""Baixa da Wikipédia em russo os artigos de temporada ("Чемпионат Узбекистана по футболу <ano>", 1992 a 2026) para
data/coleta/uzb-1/wikipedia/ru/<ano>.txt (texto cru, action=raw; redirecionamento é seguido).

Fonte nova da 1ª revisão de 16/12/2026 (docs/revisao/uzb-1.md): a matriz de resultados ("Результаты матчей") tem os
jogos que faltam na RSSSF (UZB1-014, D-136) e mostra os jogos trocados de 2000 e 2001 (UZB1-002, UZB1-003); a lista
de jogos ("Список матчей") confere as datas; a tabela e os "Бомбардиры" conferem a classificação e os artilheiros.
Consulta de 24/12/2026. O leitor é wiki_ru.py.

Uso: python coleta/uzb-1/baixar_wikipedia_ru.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "uzb-1" / "wikipedia" / "ru"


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
        n = baixar(f"Чемпионат Узбекистана по футболу {ano}", PASTA / f"{ano}.txt")
        print(ano, "404" if n is None else f"{n} bytes", flush=True)
