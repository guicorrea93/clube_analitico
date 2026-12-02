"""Baixa da Wikipédia em inglês a página da liga dos Emirados ("UAE Pro League": lista de campeões e vices de 1973/74 em
diante) para data/coleta/uae-1/wikipedia/: segunda fonte do campeão e do vice.

Uso: python coleta/uae-1/baixar_wikipedia.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "uae-1" / "wikipedia"
PAGINAS = {"en_uae_pro_league": "UAE_Pro_League"}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        b = pegar(f"https://en.wikipedia.org/w/index.php?title={titulo}&action=raw", PASTA / f"{nome}.txt", espera=1.0)
        print(nome, "404" if b is None else f"{len(b)} bytes", flush=True)
