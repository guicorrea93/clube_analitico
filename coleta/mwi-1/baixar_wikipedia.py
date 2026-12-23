"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Malawi, em inglês ("Super League of Malawi"), em
português ("Campeonato Malauiano de Futebol") e em francês ("Championnat du Malawi de football"), e os de cada temporada
que o artigo em inglês liga ("1986 Super League of Malawi", "2009–10 Super League of Malawi", "2013 Super League of
Malawi"), para data/coleta/mwi-1/wikipedia/.

Os rótulos da Wikipédia en diferem dos da RSSSF (ROTULO_WIKI): de "1986–87" a "1994–95" ela usa duas metades onde a
RSSSF tem os anos civis 1987 a 1995; "2005" é a 2005/06 da RSSSF e "2013" a 2013/14.

Uso: python coleta/mwi-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "mwi-1" / "wikipedia"
LIGA = {"en": "Super League of Malawi", "pt": "Campeonato Malauiano de Futebol",
        "fr": "Championnat du Malawi de football"}
# rótulo da Wikipédia em inglês -> temporada do pacote
ROTULO_WIKI = {**{f"{a - 1}–{a % 100:02d}": str(a) for a in range(1987, 1996)}, "2005": "2005/06", "2013": "2013/14"}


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
    """Rótulo da Wikipédia en -> temporada do pacote: "1986–87" -> "1987" e "2005" -> "2005/06" (ROTULO_WIKI);
    "2009–10" -> "2009/10", "1999–2000" -> "1999/00"; os outros anos civis ficam."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    rot = rot.strip().replace("-", "–")
    if rot in ROTULO_WIKI:
        t = ROTULO_WIKI[rot]
    elif (m := re.fullmatch(r"(\d{4})–(\d{2,4})", rot)):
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
    # links de temporada da lista de campeões ("|align=center|[[2009–10 Super League of Malawi|2009–10]]")
    pedidos = {}
    for alvo, rot in re.findall(r"\[\[([^\]|]*Super League of Malawi)\|(\d{4}(?:[–-]\d{2,4})?)\]\]", liga):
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
