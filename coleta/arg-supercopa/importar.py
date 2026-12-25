"""Supercopa Argentina (campeão da liga x campeão da Copa Argentina), 2012-2019 e 2022-2025 (arg-supercopa).

A configuração das quatro supercopas argentinas está em coleta/arg-supercopa/supercopas.py (edições, fontes, campeões da
Wikipédia); o pacote sai pelo importador comum das copas (coleta/comum-sulamerica/copa_rsssf.py).

Uso: python coleta/arg-supercopa/importar.py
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
    COPA = supercopas.copa("arg-supercopa")
    # D-75 (ARGSC-003, 24/12/2026): artilheiro só onde uma 2ª fonte confere a contagem da RSSSF. A página de cada edição na
    # Wikipédia em espanhol confere os 7 autores de 2013, 2014, 2016 e 2017 (Canteros; Puch; Acosta, Pasquini, Sand;
    # Martínez, Scocco); as outras edições ficam sem artilheiro
    COPA.artilheiros_2a_fonte = {t: "a Wikipédia em espanhol (página da edição)" for t in ("2013", "2014", "2016", "2017")}
    # "88m PK Sand" (arg2016): o "PK" é o pênalti, não parte do nome (ARGSC-001); nas linhas da página, porque os autores
    # são lidos delas (copa_rsssf._autores_inteiros), não do trecho com as trocas
    import re
    _linhas = COPA.linhas
    COPA.linhas = lambda pagina: tuple(re.sub(r"(\d{1,3}m) PK ([A-ZÀ-Ý][\w'-]+)", r"\1 \2 (pen)", l) for l in _linhas(pagina))
    supercopas.importar(COPA, supercopas.RAIZ / "docs" / "coleta" / "arg-supercopa.md")
