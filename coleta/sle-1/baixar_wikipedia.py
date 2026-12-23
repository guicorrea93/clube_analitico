"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Serra Leoa, em inglês ("Sierra Leone National Premier
League"), em francês ("Championnat de Sierra Leone de football") e em português ("Campeonato Serra-Leonês de Futebol"), e
os artigos de temporada em inglês que existirem ("2019 Sierra Leone National Premier League"; procurados pelos nomes
"<temporada> Sierra Leone National Premier League", "<temporada> Sierra Leone Premier League" e "<temporada> Leone Rock
Premier League", com "2021–22" nas de duas metades), para data/coleta/sle-1/wikipedia/. Visto em 23/12/2026: só existe
o da 2019.

A lista de campeões do artigo em inglês (seção "Previous winners") é a 2ª fonte do campeão; a do português não é
confiável (dá campeões em anos não disputados) e fica só para consulta.

Uso: python coleta/sle-1/baixar_wikipedia.py
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from wikipedia import UA, wikitexto  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "sle-1" / "wikipedia"
LIGA = {"en": "Sierra Leone National Premier League", "fr": "Championnat de Sierra Leone de football",
        "pt": "Campeonato Serra-Leonês de Futebol"}
NOMES_TEMPORADA = ("{} Sierra Leone National Premier League", "{} Sierra Leone Premier League", "{} Leone Rock Premier League")


def arquivo(temporada: str, lingua: str = "en") -> Path:
    return PASTA / f"{lingua}_{temporada.replace('/', '-')}.txt"


def lote(titulos: list[str], lingua: str) -> dict[str, str]:
    """{título pedido: wikitexto} dos que existem (seguindo os redirecionamentos)."""
    q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                                "titles": "|".join(titulos), "redirects": 1, "format": "json", "formatversion": 2})
    for tentativa in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://{lingua}.wikipedia.org/w/api.php?{q}",
                                                               headers=UA), timeout=60) as r:
                dados = json.loads(r.read())["query"]
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 5:
                raise
            time.sleep(30 * (tentativa + 1))
    volta = {}
    for x in dados.get("normalized", []) + dados.get("redirects", []):
        volta[x["to"]] = volta.get(x["from"], x["from"])
    saida = {}
    for pag in dados.get("pages", []):
        if pag.get("missing") or not pag.get("revisions"):
            continue
        original = pag["title"]
        while original in volta:
            original = volta[original]
        saida[original] = pag["revisions"][0]["slots"]["main"]["content"]
    time.sleep(3)
    return saida


def _rotulo_wiki(temporada: str) -> str:
    """"2021/22" -> "2021–22"; os anos civis ficam."""
    return f"{temporada[:4]}–{temporada[-2:]}" if "/" in temporada else temporada


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from edicoes import EDICOES
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    liga = arquivo("liga", "en").read_text(encoding="utf-8")
    pedidos = {}
    for e in EDICOES:
        if e.ano_inicio < 2008:   # (não há artigos de temporada dos anos antigos)
            continue
        for modelo in NOMES_TEMPORADA:
            pedidos[modelo.format(_rotulo_wiki(e.temporada))] = e.temporada
    titulos = list(pedidos)
    achados = {}
    for k in range(0, len(titulos), 50):
        achados.update(lote(titulos[k:k + 50], "en"))
    for alvo, w in achados.items():
        if w != liga:   # artigo que redireciona para o da liga fica de fora
            arquivo(pedidos[alvo], "en").write_text(w, encoding="utf-8")
    print("en: temporadas com artigo:", sorted({pedidos[t] for t, w in achados.items() if w != liga}))
