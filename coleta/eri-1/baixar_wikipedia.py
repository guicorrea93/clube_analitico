"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Eritreia, em inglês ("Eritrean Premier League"), em
francês ("Championnat d'Érythrée de football") e em português ("Campeonato Eritreu de Futebol"), e os de cada temporada
que a lista em inglês liga ("2019 Eritrean Premier League", a 2018/19), para data/coleta/eri-1/wikipedia/.

Só a 2018/19 tem artigo de temporada (visto em 24/12/2026), com a tabela só com os pontos (a de 6 de junho da RSSSF). As
três listas de campeões usam o ano final ("1996" é a 1995/96, "2019" a 2018/19): o edicoes.ROTULO_LISTA leva ao rótulo da
edição.

Uso: python coleta/eri-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from wikipedia import wikitexto  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "eri-1" / "wikipedia"
LIGA = {"en": "Eritrean Premier League", "fr": "Championnat d'Érythrée de football", "pt": "Campeonato Eritreu de Futebol"}


def arquivo(temporada: str, lingua: str = "en") -> Path:
    return PASTA / f"{lingua}_{temporada.replace('/', '-')}.txt"


def _temporada(rot: str) -> str | None:
    """Rótulo da lista em inglês -> temporada do pacote ("2019" -> "2018/19"; "2025–26" -> "2025/26")."""
    from edicoes import EDICOES, ROTULO_LISTA
    temps = {e.temporada for e in EDICOES}
    if (m := re.fullmatch(r"(\d{4})[–-](\d{2})", rot)):
        t = f"{m.group(1)}/{m.group(2)}"
    else:
        t = ROTULO_LISTA.get(rot, rot)
    return t if t in temps else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
        print(lingua, titulo, len(arquivo("liga", lingua).read_text(encoding="utf-8")), "caracteres")
    liga = arquivo("liga", "en").read_text(encoding="utf-8")
    # links de temporada da lista de campeões ("[[2019 Eritrean Premier League|2019]]")
    for alvo, rot in re.findall(r"\[\[(\d{4}(?:[–-]\d{2})? Eritrean Premier League)\|([^\]]+)\]\]", liga):
        t = _temporada(rot.strip())
        if t and not arquivo(t, "en").exists():
            w = wikitexto("en", alvo)
            if w:
                arquivo(t, "en").write_text(w, encoding="utf-8")
        print("temporada", rot, "->", t, "ok" if t and arquivo(t, "en").exists() else "sem artigo")
