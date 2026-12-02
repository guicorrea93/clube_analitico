"""Baixa o calendário de cada edição da liga dos Emirados no ogol ("liga-emiradense",
código 496) para data/coleta/uae-1/ogol/<fim>.json
(<fim> = ano em que a temporada termina: 2000 é 1999/00). Quais anos têm jogos: ver o log do download.

As edições vêm da página "temporada a temporada" da competição (guardada em data/coleta/uae-1/ogol/). As páginas de calendário ficam
em data/cache/ogol-uae-1/calendario_<fim>_<id>_p<n>.html (o agente 1 tira os escudos delas).

Uso: python coleta/uae-1/baixar_ogol.py [fim ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "uae-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-uae-1"


def edicoes() -> list[tuple[int, int]]:
    """[(id, ano em que termina)] até 2025/26, da página "temporada a temporada" guardada (temporadas_liga-emiradense.html):
    cada linha traz '<a href="/edition.php?id_edicao=187822">2024/25</a>'."""
    t = (PASTA / "temporadas_liga-emiradense.html").read_text(encoding="utf-8", errors="ignore")
    eds = re.findall(r'id_edicao=(\d+)">\s*(\d{4})/(\d{2})\s*<', t)
    return sorted({(int(i), int(a) + 1) for i, a, _ in eds if int(a) + 1 <= 2026}, key=lambda x: -x[1])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    anos = {int(a) for a in sys.argv[1:]}
    for ed, fim in edicoes():
        if anos and fim not in anos:
            continue
        jogos = calendario(ed, CACHE, f"calendario_{fim}")
        (PASTA / f"{fim}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        print(fim, ed, len(jogos), "jogos", flush=True)
