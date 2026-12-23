"""Copa da liga boliviana (bol-copa-liga): a Copa de la División Profesional (Copa DivPro; "Copa Tigo" em 2023, "Copa
Paceña" em 2025 e 2026), 2023, 2025 e 2026 (fase 4 do plano único, letra b; escopo aprovado pelo Guilherme em 23/12/2026).

A configuração das duas copas da liga boliviana está em coleta/bol-copa-liga/copas_bol.py (edições, fontes, campeões da
Wikipédia); os jogos de 2026 vêm da Wikipédia em espanhol (coleta/bol-copa-liga/wiki_copa.py); o pacote sai pelo
importador comum das copas (coleta/comum-sulamerica/copa_rsssf.py).

Uso: python coleta/bol-copa-liga/importar.py
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

_ARQ = Path(__file__).resolve().parent.parent / "bol-copa-liga" / "copas_bol.py"
_spec = importlib.util.spec_from_file_location("copas_bol", _ARQ)
copas_bol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(copas_bol)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    copas_bol.rodar("bol-copa-liga")
