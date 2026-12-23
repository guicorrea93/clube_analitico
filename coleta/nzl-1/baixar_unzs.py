"""Baixa do Ultimate New Zealand Soccer a página da fase nacional da liga neozelandesa para data/coleta/nzl-1/unzs/, para
conferir a temporada de 2026 (a RSSSF ainda não tem a nz2026; conferir.py --fontes). As ligas regionais de 2026 já estão
em data/coleta/nzl-2/unzs/ (Northern_2026, Central_2026, Southern_2026, baixadas pela nzl-2). Não baixa de novo o que já
tem (apague o arquivo para atualizar: a página é a da temporada corrente).

Uso: python coleta/nzl-1/baixar_unzs.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
from baixar import pegar  # noqa: E402

DEST = AQUI.parent.parent / "data" / "coleta" / "nzl-1" / "unzs"
PAGINAS = {"national_league_2026": "Scoreboard/national_league.htm"}   # baixada em 23/12/2026, com a temporada encerrada


def main() -> None:
    for nome, url in PAGINAS.items():
        b = pegar("https://www.ultimatenzsoccer.com/" + url, DEST / f"{nome}.htm", espera=2.0)
        print(nome, "-" if b is None else len(b), flush=True)


if __name__ == "__main__":
    main()
