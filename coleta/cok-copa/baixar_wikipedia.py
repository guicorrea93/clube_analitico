"""Baixa da Wikipédia em inglês o artigo "Cook Islands Cup" (lista de campeões) e o da edição de 2025 ("2025 Cook Islands
Cup", com os jogos) para data/coleta/cok-copa/wikipedia/. Segunda fonte do campeão e dos jogos de 2025.

Uso: python coleta/cok-copa/baixar_wikipedia.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from wikipedia import wikitexto  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "cok-copa" / "wikipedia"
ARTIGOS = {"en.wiki": "Cook Islands Cup", "2025.wiki": "2025 Cook Islands Cup"}


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    for arq, titulo in ARTIGOS.items():
        p = DEST / arq
        if not p.exists():
            txt = wikitexto("en", titulo)
            if txt:
                p.write_text(txt, encoding="utf-8")
        print(p.name, p.exists())


if __name__ == "__main__":
    main()
