"""Baixa as páginas da NSL no ozfootball.net (arquivo de John Punshon e Greg Stock) para data/coleta/aus-1/ozfootball/.

Fonte aceita pelo Guilherme na D-124 (AUS1-D1, 16/12/2026): os jogos que faltam de 1984 a 1993/94 (e de 1994/95 e 1995/96:
estendida pelo Guilherme em 24/12/2026), as datas que o pacote não tem e os artilheiros (D-75), só onde fecha com a
RSSSF, com aviso.
- 1977 a 1993/94: <ano>NSLResults.html (todos os jogos), <ano>NSLTable.html e <ano>NSLGoalscorers.html;
- 1994/95 a 2003/04: o índice da temporada (NSL.html), a tabela (ALTable.html ou NSLTable.html), os artilheiros
  (TopScore.html) e, de 1994/95 a 2001/02, as rodadas (RoundNN.html) e a fase final (Playoff.html): de 1996/97 a
  2001/02 para as datas e os mandos (AUS1-004, AUS1-031, AUS1-032); em 1994/95 e 1995/96 para os jogos da fase regular
  (D-124 estendida pelo Guilherme em 24/12/2026); de 1996/97 a 2003/04 também para os autores e o público (pendências de
  fonte de 25/12/2026; 2002/03 e 2003/04 baixadas nesse dia, com as rodadas do grupo do título, PRoundNN.html);
- a lista de campeões (NSLchamps.shtml).
O nome do arquivo é o caminho com "_" ("ark_NSL_1984_1984NSLResults.html"). Download educado (comum-asia/baixar.py).

Uso: python coleta/aus-1/baixar_ozfootball.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "aus-1" / "ozfootball"
BASE = "https://www.ozfootball.net/"
RODADAS = ("9495", "9596", "9697", "9798", "9899", "19992000", "20002001", "20012002", "20022003", "20032004")


def baixa(caminho: str) -> bytes | None:
    return pegar(BASE + caminho, PASTA / caminho.replace("/", "_"), espera=2.0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    idx = baixa("ark/NSL/NSL.shtml").decode("latin-1")
    links = sorted(set(re.findall(r'href="(ark/NSL/[^"]+)"', idx)))
    links = [l for l in links if re.search(r"Results|Table|Goalscorers|TopScore|/NSL\.html|NSLchamps", l)]
    for l in links:
        d = baixa(l)
        print(l, len(d) if d else None, flush=True)
    for pasta in RODADAS:
        s = (PASTA / f"ark_NSL_{pasta}_NSL.html").read_bytes().decode("latin-1")
        for l in sorted(set(re.findall(r'(?i)href="?((?:P?Round\d+|Playoff)\.html)', s))):
            d = baixa(f"ark/NSL/{pasta}/{l}")
            print(pasta, l, len(d) if d else None, flush=True)
