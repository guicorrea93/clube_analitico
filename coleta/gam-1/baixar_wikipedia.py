"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Gâmbia, em inglês ("GFF League First Division"; "GFA
League First Division" redireciona para ele) e em francês ("Championnat de Gambie de football"), e os de cada temporada
que a lista do artigo em inglês liga ("2003–04 First Division (The Gambia)", "2005 First Division (The Gambia)" a "2009
First Division (The Gambia)", "2015–16 GFA League First Division" a "2018–19 GFA League First Division"), para
data/coleta/gam-1/wikipedia/. Não há artigo da liga em português (visto em 23/12/2026).

O artigo em inglês chama a edição de 2021 de "2020–21" e a de 2023 de "2022–23"; o "1999–2000" é a 1999/00.

Uso: python coleta/gam-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "gam-1" / "wikipedia"
LIGA = {"en": "GFF League First Division", "fr": "Championnat de Gambie de football"}
# rótulo da Wikipédia em inglês -> temporada do pacote (a de 2021 é a "2020–21"; a de 2023, a "2022–23")
ROTULO_WIKI = {"2020–21": "2021", "2020-21": "2021", "2022–23": "2023", "2022-23": "2023"}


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


def temporada(rot: str) -> str | None:
    """Rótulo da Wikipédia -> temporada do pacote: "1998–99" -> "1998/99", "1999–2000" -> "1999/00"; "2020–21" -> "2021" e
    "2022–23" -> "2023" (ROTULO_WIKI); os anos civis ficam."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    rot = rot.strip()
    if rot in ROTULO_WIKI:
        t = ROTULO_WIKI[rot]
    elif (m := re.fullmatch(r"(\d{4})[–-](\d{2,4})", rot)):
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
    liga = arquivo("liga", "en").read_text(encoding="utf-8").replace("&ndash;", "–")
    # links de temporada da lista de campeões ("[[2005 First Division (The Gambia)|2005]]", "[[2015–16 GFA League First
    # Division|2015–16]]")
    pedidos = {}
    for alvo, rot in re.findall(r"\[\[([^\]|]*First Division[^\]|]*)\|(\d{4}(?:[–-]\d{2,4})?)\]\]", liga):
        t = temporada(rot)
        if t:
            pedidos[alvo] = t
    titulos = list(pedidos)
    achados = {}
    for k in range(0, len(titulos), 50):
        achados.update(lote(titulos[k:k + 50], "en"))
    for alvo, w in achados.items():
        if w != liga:   # artigo que redireciona para o da liga fica de fora
            arquivo(pedidos[alvo], "en").write_text(w, encoding="utf-8")
    print("en", len(achados), "de", len(pedidos), "temporadas com artigo;", "faltam:",
          sorted(pedidos[t] for t in set(pedidos) - set(achados)))
