"""Baixa o wikitexto do artigo "Fiji FA Cup Tournament" da Wikipédia em inglês (lista de finais, com a sede) para
data/coleta/fij-copa/wikipedia/fact.wiki. Segunda fonte do campeão e da final.

Uso: python coleta/fij-copa/baixar_wikipedia.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from wikipedia import wikitexto  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "fij-copa" / "wikipedia"
ARTIGOS = {"fact.wiki": "Fiji FA Cup Tournament"}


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
