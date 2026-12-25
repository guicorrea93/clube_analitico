"""Trofeo de Campeones (entre os campeões da Liga Profissional), 2019-2026; 2020 sem campeão (arg-trofeo-campeones).

A configuração das quatro supercopas argentinas está em coleta/arg-supercopa/supercopas.py (edições, fontes, campeões da
Wikipédia); o pacote sai pelo importador comum das copas (coleta/comum-sulamerica/copa_rsssf.py).

Uso: python coleta/arg-trofeo-campeones/importar.py
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

_ARQ = Path(__file__).resolve().parent.parent / "arg-supercopa" / "supercopas.py"
_spec = importlib.util.spec_from_file_location("supercopas", _ARQ)
supercopas = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(supercopas)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    COPA = supercopas.copa("arg-trofeo-campeones")
    # D-75 (ARGTC-005, 24/12/2026): artilheiro só onde uma 2ª fonte confere. 2026: a contagem da Wikipédia em espanhol
    # (Driussi, Almada, Montiel, Correa) bate com a ficha da Liga Profesional ("River 4 (Driussi, Almada, Montiel y
    # Correa)", ligaprofesional.ar, 19/12/2026); as outras edições ficam sem artilheiro
    COPA.artilheiros_2a_fonte = {"2026": "a ficha da Liga Profesional (ligaprofesional.ar)"}
    supercopas.importar(COPA, supercopas.RAIZ / "docs" / "coleta" / "arg-trofeo-campeones.md")
    # ARGTC-001 (revisão de 23/12/2026): a edição de 2020 teve 3 participantes (Wikipédia em espanhol, "Trofeo de Campeones
    # de la Liga Profesional 2020"; RSSSF arg2020, "Final: TBD" com Boca Juniors x River Plate): o Boca Juniors, já
    # classificado à final que nunca foi jogada, não tem jogo e por isso não entra na conta do importador comum (num_clubes =
    # clubes da classificação). Fica 3 no edicoes.csv; o Boca está na observação da edição (supercopas.py)
    import csv
    arq = supercopas.RAIZ / "data" / "coleta" / "arg-trofeo-campeones" / "pacote" / "edicoes.csv"
    with open(arq, encoding="utf-8", newline="") as f:
        ls = list(csv.reader(f))
    col = ls[0].index("num_clubes")
    for r in ls[1:]:
        if r[0] == "2020":
            assert r[col] == "2", r
            r[col] = "3"
    with open(arq, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(ls)
