"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Guiné Equatorial em inglês ("Equatoguinean Primera
División"), francês ("Championnat de Guinée équatoriale de football"), português ("Campeonato Guinéu-Equatoriano de
Futebol") e espanhol ("Liga de Fútbol de Guinea Ecuatorial"), e os de temporada que o artigo em inglês liga ("2025–26
Equatoguinean Primera División"), para data/coleta/eqg-1/wikipedia/.

As listas de campeões dos quatro batem com a RSSSF de 1979 a 2024/25 (visto em 23/12/2026); a em inglês é a 2ª fonte
do campeão (wiki_tabelas.campeoes), com os rótulos dela: "2017" e "2018" são a 2016/17 e a 2017/18, "2022–23" é a
"2023" e a "2025–26" (só no quadro do topo do artigo) é a "2026". Nenhum dos artigos traz artilheiros.

Uso: python coleta/eqg-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from wikipedia import wikitexto  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "eqg-1" / "wikipedia"
LIGA = {"en": "Equatoguinean Primera División", "fr": "Championnat de Guinée équatoriale de football",
        "pt": "Campeonato Guinéu-Equatoriano de Futebol", "es": "Liga de Fútbol de Guinea Ecuatorial"}
# rótulo da Wikipédia em inglês -> temporada do pacote
ROTULO_WIKI = {"2015–16": "2015/16", "2017": "2016/17", "2018": "2017/18", "2018–19": "2018/19", "2019–20": "2019/20",
               "2021–22": "2021/22", "2022–23": "2023", "2023–24": "2023/24", "2024–25": "2024/25", "2025–26": "2026"}


def arquivo(temporada: str, lingua: str = "en") -> Path:
    return PASTA / f"{lingua}_{temporada.replace('/', '-')}.txt"


def temporada(rot: str) -> str | None:
    """Rótulo da Wikipédia em inglês -> temporada do pacote ("2015–16" -> "2015/16", "2017" -> "2016/17", "1990" ->
    "1990"); None fora das edições."""
    from edicoes import EDICOES
    rot = rot.strip().replace("-", "–")
    t = ROTULO_WIKI.get(rot, rot)
    return t if t in {e.temporada for e in EDICOES} else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
        print(lingua, titulo, len(arquivo("liga", lingua).read_text(encoding="utf-8")), "caracteres")
    liga = arquivo("liga", "en").read_text(encoding="utf-8")
    for alvo, rot in sorted(set(re.findall(r"\[\[(\d{4}[–-]\d{2} Equatoguinean Primera División)\|([^\]]+)\]\]", liga))):
        t = temporada(rot)
        if not t or arquivo(t, "en").exists():
            continue
        w = wikitexto("en", alvo)
        if w:
            arquivo(t, "en").write_text(w, encoding="utf-8")
        print(alvo, "->", t, "ok" if w else "não existe")
