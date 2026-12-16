"""Baixa da Wikipédia os artigos da Coupe de Calédonie para data/coleta/ncl-copa/wikipedia/: a lista de finais em inglês
("Coupe de Calédonie") e em francês ("Coupe de Nouvelle-Calédonie de football"), e os artigos das edições de 2018 e 2019
(inglês; os jogos das oitavas em diante). Segunda fonte das finais e dos jogos de 2018 e 2019.

Uso: python coleta/ncl-copa/baixar_wikipedia.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from wikipedia import wikitexto  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "ncl-copa" / "wikipedia"
ARTIGOS = {"en.wiki": ("en", "Coupe de Calédonie"), "fr.wiki": ("fr", "Coupe de Nouvelle-Calédonie de football"),
           "2018.wiki": ("en", "2018 Coupe de Calédonie"), "2019.wiki": ("en", "2019 Coupe de Calédonie")}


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
