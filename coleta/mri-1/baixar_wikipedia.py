"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Maurício, em inglês ("Mauritian Premier League"), em
francês ("Championnat de Maurice de football") e em português ("Campeonato Mauriciano de Futebol"), e os de cada
temporada que os artigos en e fr ligam ("2010 Mauritian League", "2016–17 Mauritian Premier League", "Championnat de
Maurice de football 2003-2004"), para data/coleta/mri-1/wikipedia/.

Rótulos que não são os do pacote: a "2023–24" (en, fr e pt) é a 2024 da RSSSF; a "2010/2011" do fr (o artigo
"Championnat de Maurice de football 2011") é a 2011; a "2000–01" do pt é a 2001 (ROTULO_WIKI).

Uso: python coleta/mri-1/baixar_wikipedia.py
"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from wikipedia import UA, wikitexto  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "mri-1" / "wikipedia"
LIGA = {"en": "Mauritian Premier League", "fr": "Championnat de Maurice de football",
        "pt": "Campeonato Mauriciano de Futebol"}
# rótulo da Wikipédia -> temporada do pacote
ROTULO_WIKI = {"2023–24": "2024", "2023-24": "2024", "2023-2024": "2024", "2010/2011": "2011", "2000–01": "2001",
               "2000-01": "2001"}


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


def temporada_wiki(rot: str) -> str | None:
    """Rótulo da Wikipédia -> temporada do pacote: "1998–99" e "1998-1999" -> "1998/99"; "2023–24" -> "2024"
    (ROTULO_WIKI); os anos civis ficam."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    rot = rot.strip()
    if rot in ROTULO_WIKI:
        t = ROTULO_WIKI[rot]
    elif (m := re.fullmatch(r"(\d{4})\s*[–/-]\s*(\d{2,4})", rot)):
        t = f"{m.group(1)}/{m.group(2)[-2:]}"
    else:
        t = rot
    return t if t in temps else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    for lingua in ("en", "fr"):
        liga = arquivo("liga", lingua).read_text(encoding="utf-8").replace("&ndash;", "–")
        # links de temporada da lista de campeões ("[[2010 Mauritian League|2010]]", "[[Championnat de Maurice de
        # football 2003-2004|2003-2004]]"): os que ligam a um artigo do campeonato com uma temporada como rótulo
        pedidos = {}
        for alvo, rot in re.findall(r"\[\[([^\]|]*(?:Mauritian|Maurice)[^\]|]*)\|(\d{4}(?:\s*[–/-]\s*\d{2,4})?)\]\]", liga):
            t = temporada_wiki(rot)
            if t:
                pedidos[alvo] = t
        titulos = list(pedidos)
        achados = {}
        for k in range(0, len(titulos), 50):
            achados.update(lote(titulos[k:k + 50], lingua))
        for alvo, w in achados.items():
            if w != liga:   # artigo que redireciona para o da liga fica de fora
                arquivo(pedidos[alvo], lingua).write_text(w, encoding="utf-8")
        print(lingua, len(achados), "de", len(pedidos), "temporadas com artigo;", "faltam:",
              sorted(pedidos[t] for t in set(pedidos) - set(achados)))
