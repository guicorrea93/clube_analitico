"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Burundi, em inglês ("Burundi Ligue A"), francês
("Championnat du Burundi de football") e português ("Campeonato Burundiano de Futebol"), e os de cada temporada que
existam, em francês ("Championnat du Burundi de football 2010", "... 2010-2011") e em inglês ("2018–19 Burundi Ligue
A"), para data/coleta/bdi-1/wikipedia/.

A lista de campeões do artigo em francês vai de 1963 a 2025-26 (o rótulo da 2025-26 aparece como "2024-2026"); a do
inglês, de 1963 a 2023-24; a do português (sem fontes), de 1963 a 2025-26.

Uso: python coleta/bdi-1/baixar_wikipedia.py
"""
from __future__ import annotations

import json
import re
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "bdi-1" / "wikipedia"
LIGA = {"en": "Burundi Ligue A", "fr": "Championnat du Burundi de football", "pt": "Campeonato Burundiano de Futebol"}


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


def pedidos(lingua: str) -> dict[str, str]:
    """{título do artigo de temporada: temporada do pacote} (2010 e 2010/11 a 2025/26)."""
    from edicoes import EDICOES
    saida = {}
    for e in EDICOES:
        if e.ano_inicio < 2009:
            continue
        if lingua == "fr":
            rot = e.temporada if "/" not in e.temporada else f"{e.ano_inicio}-{e.ano_fim}"
            saida[f"Championnat du Burundi de football {rot}"] = e.temporada
        elif lingua == "en":
            rot = e.temporada if "/" not in e.temporada else f"{e.ano_inicio}–{e.temporada[-2:]}"
            saida[f"{rot} Burundi Ligue A"] = e.temporada
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    for lingua in ("fr", "en"):
        liga = arquivo("liga", lingua).read_text(encoding="utf-8")
        ped = pedidos(lingua)
        titulos = list(ped)
        achados = {}
        for k in range(0, len(titulos), 50):
            achados.update(lote(titulos[k:k + 50], lingua))
        for alvo, w in achados.items():
            if w != liga and not re.match(r"(?i)#redirect", w):   # artigo que redireciona para o da liga fica de fora
                arquivo(ped[alvo], lingua).write_text(w, encoding="utf-8")
        print(lingua, len(achados), "de", len(ped), "temporadas com artigo;", "faltam:",
              sorted(ped[t] for t in set(ped) - set(achados)))
