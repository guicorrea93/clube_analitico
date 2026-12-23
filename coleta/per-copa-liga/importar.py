"""Copa da Liga Peruana: a Copa de la Liga 2026 (Copa Caliente de la Liga), clubes da Liga1 e da Liga2 (per-copa-liga).

A configuração das quatro copas da liga peruana está em coleta/per-copa-liga/copas_per.py (edições, fontes, clubes,
campeões da Wikipédia); o pacote sai pelo importador comum das copas (coleta/comum-sulamerica/copa_rsssf.py).

Uso: python coleta/per-copa-liga/importar.py
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

_ARQ = Path(__file__).resolve().parent.parent / "per-copa-liga" / "copas_per.py"
_spec = importlib.util.spec_from_file_location("copas_per", _ARQ)
copas_per = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(copas_per)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    copas_per.rodar("per-copa-liga")
