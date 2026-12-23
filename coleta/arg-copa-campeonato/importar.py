"""Copa Campeonato de Primera División 2013/14 (campeões do Inicial e do Final), jogo único (arg-copa-campeonato).

A configuração das quatro supercopas argentinas está em coleta/arg-supercopa/supercopas.py (edições, fontes, campeões da
Wikipédia); o pacote sai pelo importador comum das copas (coleta/comum-sulamerica/copa_rsssf.py).

Uso: python coleta/arg-copa-campeonato/importar.py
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
    supercopas.rodar("arg-copa-campeonato")
