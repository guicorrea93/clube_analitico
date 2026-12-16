"""Baixa da Wikipédia os artigos da copa da FTF para data/coleta/tah-copa/wikipedia/: a lista de finais em francês ("Coupe
de Polynésie française de football": campeão, vice e placar de 1938 a 2026), a lista em inglês ("Tahiti Cup") e os
artigos das edições de 2015/16 a 2020/21 (inglês; os jogos). Segunda fonte das finais e dos jogos dessas edições.

Uso: python coleta/tah-copa/baixar_wikipedia.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from wikipedia import wikitexto  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "tah-copa" / "wikipedia"
ARTIGOS = {"fr.wiki": ("fr", "Coupe de Polynésie française de football"), "en.wiki": ("en", "Tahiti Cup"),
           **{f"{a}.wiki": ("en", f"{a - 1}–{a % 100:02d} Tahiti Cup") for a in range(2016, 2022)}}


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for arq, (lingua, titulo) in ARTIGOS.items():
        p = DEST / arq
        if not p.exists():
            txt = wikitexto(lingua, titulo)
            if txt:
                p.write_text(txt, encoding="utf-8")
        print(p.name, p.exists(), p.stat().st_size if p.exists() else 0)


if __name__ == "__main__":
    main()
