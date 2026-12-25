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
