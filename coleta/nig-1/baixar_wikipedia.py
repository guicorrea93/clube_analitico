"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Níger, em inglês ("Super Ligue (Niger)", para onde
"Niger Premier League" redireciona), em francês ("Championnat du Niger de football") e em português ("Campeonato Nigerino
de Futebol"), e os artigos de temporada que a lista "Previous champions" do artigo em inglês liga ("2015–16 Ligue 1
(Niger)", "2020–21 Super Ligue (Niger)", "2024-25 Ligue 1 (Niger)"), para data/coleta/nig-1/wikipedia/. Só há artigos de
temporada de 2015/16 em diante (visto em 23/12/2026); o francês e o português não ligam nenhum.

Uso: python coleta/nig-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "nig-1" / "wikipedia"
LIGA = {"en": "Super Ligue (Niger)", "fr": "Championnat du Niger de football", "pt": "Campeonato Nigerino de Futebol"}
# rótulo da Wikipédia -> temporada do pacote, quando não é o mesmo ("2019–2020" é a 2019/20)
ROTULO_WIKI: dict[str, str] = {}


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


def _temporada(rot: str) -> str | None:
    """Rótulo da lista de campeões -> temporada do pacote: "2015–16" -> "2015/16", "2019–2020" -> "2019/20"; os anos
    civis ficam."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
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
    for lingua in LIGA:
        liga = arquivo("liga", lingua).read_text(encoding="utf-8").replace("&ndash;", "–")
        # links de temporada da lista de campeões ("[[2015–16 Ligue 1 (Niger)|2015–16]]", "[[2020–21 Super Ligue
        # (Niger)|2020–21]]"): os que ligam a um artigo da liga com uma temporada como rótulo
        pedidos = {}
        for alvo, rot in re.findall(r"\[\[([^\]|]*(?:Ligue 1|Super Ligue|Championnat)[^\]|]*\(Niger\)[^\]|]*)\|"
                                    r"(\d{4}(?:[–-]\d{2,4})?)\]\]", liga):
            t = _temporada(rot.strip())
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
