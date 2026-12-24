"""Confere no ogol se há a 1ª divisão da Eritreia e grava data/coleta/eri-1/ogol/edicoes.json.

O ogol não tem a liga (visto em 24/12/2026): a página do país (ogol.com.br/pais/eritreia, guardada em
data/coleta/eri-1/ogol/pais.html) só liga uma competição nacional, a "Taça da Eritrea" (/competicao/taca-da-eritrea/2992,
6 edições de 2004/05 a 2012/13, quase sem jogos), e os nomes de liga tentados (/competicao/eritrean-premier-league,
campeonato-eritreu, liga-da-eritreia, eritrea-premier-league, campeonato-da-eritreia) voltam para /competicoes. O script
baixa a página do país (conferindo o canonical: o ogol às vezes devolve outra página, e então apaga, espera e tenta de
novo), lista as competições que ela liga e grava edicoes.json vazio se nenhuma é a liga. Se um dia o ogol tiver a liga,
o script avisa e para: aí o baixar_ogol da moz-1 é o modelo (calendário de cada edição com o ogol.calendario comum).

Uso: python coleta/eri-1/baixar_ogol.py
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "eri-1" / "ogol"
URL = "https://www.ogol.com.br/pais/eritreia"
# competições de copa (não são a liga)
COPAS = re.compile(r"ta[çc]a|copa|cup|supertaça", re.I)


def pais() -> str:
    """A página do país no ogol (o canonical tem de ser /pais/eritreia)."""
    arq = PASTA / "pais.html"
    for tentativa in range(6):
        if not arq.exists():
            pegar(URL, arq, espera=2.5)
        t = arq.read_text(encoding="utf-8", errors="ignore") if arq.exists() else ""
        if re.search(r'<link[^>]+rel="canonical"[^>]+/pais/eritreia', t) or "/pais/eritreia\"" in t:
            return t
        arq.unlink(missing_ok=True)
        time.sleep(15 * (tentativa + 1))
    raise SystemExit("o ogol não devolveu a página da Eritreia")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    t = pais()
    comps = sorted(set(re.findall(r'href="(?:https://www\.ogol\.com\.br)?/competicao/([\w-]+)/(\d+)"[^>]*>\s*([^<]*)', t)))
    print("competições ligadas pela página do país:", [(s, i, n.strip()) for s, i, n in comps])
    ligas = [(s, i) for s, i, n in comps if not COPAS.search(s) and not COPAS.search(n)]
    if ligas:
        raise SystemExit(f"o ogol tem competição que pode ser a liga: {ligas} (baixar os calendários, modelo moz-1)")
    (PASTA / "edicoes.json").write_text("[]", encoding="utf-8")
    print("o ogol não tem a liga da Eritreia: edicoes.json vazio")
