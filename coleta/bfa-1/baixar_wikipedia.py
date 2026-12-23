"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Burkina Faso, em inglês ("Ligue 1 (Burkina Faso)") e em
francês ("Championnat du Burkina Faso de football"), e os de cada temporada que eles ligam ("2013–14 Burkinabé Premier
League", "Championnat du Burkina Faso de football 2013-2014"), para data/coleta/bfa-1/wikipedia/. Não há artigo em
português (o Wikidata Q769090 não tem ptwiki; visto em 22/12/2026).

A lista de campeões do artigo en usa os rótulos das temporadas ("1961", "1963–64", "1988–89", "2000", "2007", "2013",
"2013–14"); o "1961" é a 1960/61. O palmarès do artigo fr usa o ano do fim ("2003" é a 2002/03, "2014" a 2013/14).

Uso: python coleta/bfa-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "bfa-1" / "wikipedia"
LIGA = {"en": "Ligue 1 (Burkina Faso)", "fr": "Championnat du Burkina Faso de football"}
# rótulo da lista de campeões da Wikipédia en -> temporada do pacote (a 1960/61 é o "1961")
ROTULO_WIKI = {"1961": "1960/61"}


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


def temporada_wiki(rot: str, lingua: str) -> str | None:
    """Rótulo da lista de campeões -> temporada do pacote. en: "1963–64" -> "1963/64", "1961" -> "1960/61"
    (ROTULO_WIKI), os anos civis ficam; fr: o ano do fim ("2003" -> "2002/03", pela lista da RSSSF)."""
    from edicoes import EDICOES, ROTULO_LISTA
    temps = {e.temporada for e in EDICOES}
    rot = rot.strip()
    if lingua == "fr":
        t = ROTULO_LISTA.get(rot[-4:]) if re.fullmatch(r"\d{4}", rot) else None
    elif rot in ROTULO_WIKI:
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
    for lingua in LIGA:
        liga = arquivo("liga", lingua).read_text(encoding="utf-8").replace("&ndash;", "–")
        # links de temporada da lista de campeões ("[[2013–14 Burkinabé Premier League|2013–14]]", "[[Championnat du
        # Burkina Faso de football 2013-2014|2014]]")
        pedidos = {}
        for alvo, rot in re.findall(r"\[\[([^\]|]*(?:Burkinab|Championnat du Burkina)[^\]|]*)\|(\d{4}(?:[–-]\d{2,4})?)\]\]",
                                    liga):
            t = temporada_wiki(rot, lingua)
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
