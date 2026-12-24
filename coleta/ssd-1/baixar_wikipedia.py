"""Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato do Sudão do Sul para data/coleta/ssd-1/wikipedia/:
- en "South Sudan Premier League" (a liga de 2024/25 em diante: campeões, tabela de 2024-25 e "Top goalscorers");
- en "South Sudan National League" (a competição entre campeões regionais de 2011/12 a 2023, hoje a 2ª divisão;
  "South Sudan Football Championship" redireciona para ele);
- fr "Championnat du Soudan du Sud de football" (o "Palmarès" de 2012 a 2026: a 2ª fonte do campeão);
- pt "Campeonato Sul-Sudanês de Futebol" (desatualizado: vai só até 2021);
- e os artigos de temporada que o en da Premier League liga ("2024–25 South Sudan Premier League", "2025–26 ..."),
  quando existem (visto em 24/12/2026: nenhum existe).

Uso: python coleta/ssd-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from wikipedia import wikitexto  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "ssd-1" / "wikipedia"
# arquivo -> (língua, título)
ARTIGOS = {"en_liga": ("en", "South Sudan Premier League"),
           "en_national_league": ("en", "South Sudan National League"),
           "fr_liga": ("fr", "Championnat du Soudan du Sud de football"),
           "pt_liga": ("pt", "Campeonato Sul-Sudanês de Futebol")}
# rótulo do artigo de temporada da Wikipédia en -> temporada do pacote (a "2024–25" é a 2025 da RSSSF)
ROTULO_WIKI = {"2024–25": "2025", "2025–26": "2025/26"}


def arquivo(temporada: str, lingua: str = "en") -> Path:
    """Artigo de temporada (en_2025.txt, en_2025-26.txt); temporada "liga": o artigo da liga (en_liga.txt)."""
    return PASTA / f"{lingua}_{temporada.replace('/', '-')}.txt"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for nome, (lingua, titulo) in ARTIGOS.items():
        arq = PASTA / f"{nome}.txt"
        if not arq.exists():
            arq.write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
        print(nome, len(arq.read_text(encoding="utf-8")), "caracteres", flush=True)
    liga = (PASTA / "en_liga.txt").read_text(encoding="utf-8")
    for rot in sorted(set(re.findall(r"\[\[(\d{4}–\d{2}) South Sudan Premier League", liga))):
        temp = ROTULO_WIKI.get(rot)
        if not temp or arquivo(temp).exists():
            continue
        w = wikitexto("en", f"{rot} South Sudan Premier League")
        if w and not w.lstrip().upper().startswith("#REDIRECT"):
            arquivo(temp).write_text(w, encoding="utf-8")
        print(rot, "->", temp, "artigo" if w else "não existe", flush=True)
