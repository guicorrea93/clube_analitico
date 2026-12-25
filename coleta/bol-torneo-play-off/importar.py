"""Torneo Play Off da liga boliviana (bol-torneo-play-off): o Torneo Play Off de la Liga (2008 e 2009) e o Torneo de
Invierno (2010), o terceiro torneio curto da LFPB, em mata-mata (fase 4 do plano único, letra b; escopo aprovado pelo
Guilherme em 23/12/2026).

A configuração das duas copas da liga boliviana está em coleta/bol-copa-liga/copas_bol.py (edições, fontes, campeões da
Wikipédia); o pacote sai pelo importador comum das copas (coleta/comum-sulamerica/copa_rsssf.py), com as páginas da RSSSF
da bol-1 (bol08, bol09, bol2010).

Uso: python coleta/bol-torneo-play-off/importar.py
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
    COPA = copas_bol.copa("bol-torneo-play-off")
    # D-75 (BOLPO-002, 24/12/2026): artilheiro só onde uma 2ª fonte confere a contagem da RSSSF. 2010: a página da
    # Wikipédia em espanhol do Torneo de Invierno dá William Ferreira, 8 (igual); 2008 e 2009 sem 2ª fonte: sem artilheiro
    COPA.artilheiros_2a_fonte = {"2010": "a Wikipédia em espanhol (página da edição)"}
    copas_bol.importar(COPA, copas_bol.RAIZ / "docs" / "coleta" / "bol-torneo-play-off.md")
