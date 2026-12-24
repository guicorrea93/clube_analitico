"""Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato de São Tomé e Príncipe, em inglês ("São Tomé and
Príncipe Championship"), em português ("Campeonato Santomense de Futebol") e em francês ("Championnat de Sao
Tomé-et-Principe de football"), para data/coleta/stp-1/wikipedia/.

A lista "Since independence" do artigo em inglês rotula pelo ano do fim ("1977" é a 1976/77; "2009–10" e "2021–22" com os
dois anos) e vai de 1977 a 2025; o palmarès do artigo em francês vai de 1977 a 2026 (a 2026 só está nele). Os artigos de
temporada (en de 2016 a 2019, 2023 e 2026; fr de 2015 a 2026) não são baixados: tratam sobretudo das ligas das ilhas, e a
fase nacional é só a final (a conferência é o placar, não uma tabela).

Uso: python coleta/stp-1/baixar_wikipedia.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from wikipedia import wikitexto  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "stp-1" / "wikipedia"
LIGA = {"en": "São Tomé and Príncipe Championship", "pt": "Campeonato Santomense de Futebol",
        "fr": "Championnat de Sao Tomé-et-Principe de football"}


def arquivo(temporada: str, lingua: str = "en") -> Path:
    return PASTA / f"{lingua}_{temporada.replace('/', '-')}.txt"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
        print(lingua, titulo, len(arquivo("liga", lingua).read_text(encoding="utf-8")), "caracteres")
