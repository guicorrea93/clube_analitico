"""Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato de Madagascar, em francês ("Championnat de
Madagascar de football"), em inglês ("Malagasy Pro League") e em português ("Campeonato Malgaxe de Futebol"), e os
artigos de temporada que as listas de campeões ligam (fr: "Championnat de Madagascar de football 2010" ...
"Championnat de Madagascar de football 2025-2026"; en: "2016 THB Champions League" ... "2019 THB Champions League"),
para data/coleta/mad-1/wikipedia/.

A lista em francês ("Palmarès", 1962 a 2026) é a 2ª fonte do campeão: rotula pelo ano do fim ("2022" é a 2021/22,
"2026" a 2025/26); o título do artigo ligado dá a temporada ("...2020-2021|2021" é a Pro League 2021, "...2023-2024|2024"
a de 2024). ROTULO_WIKI: rótulo da lista -> temporada do pacote.

Uso: python coleta/mad-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "mad-1" / "wikipedia"
LIGA = {"fr": "Championnat de Madagascar de football", "en": "Malagasy Pro League", "pt": "Campeonato Malgaxe de Futebol"}
# rótulo das listas de campeões (fr e en) -> temporada do pacote, de 2020 em diante (até 2019, o ano civil)
ROTULO_WIKI = {"2021": "2021", "2022": "2021/22", "2023": "2022/23", "2024": "2024", "2025": "2024/25", "2026": "2025/26"}


def arquivo(temporada: str, lingua: str = "fr") -> Path:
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
    """Rótulo da lista ("1962", "2022") -> temporada do pacote ("1962", "2021/22"); None se não está no pacote."""
    from edicoes import EDICOES
    t = ROTULO_WIKI.get(rot, rot if rot < "2020" else None)
    return t if t in {e.temporada for e in EDICOES} else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    for lingua, rx in (("fr", r"\[\[(Championnat de Madagascar de football \d{4}(?:-\d{4})?)\|(\d{4})\]\]"),
                       ("en", r"\[\[(\d{4} THB Champions League)\|(\d{4})\]\]")):
        liga = arquivo("liga", lingua).read_text(encoding="utf-8")
        pedidos = {alvo: t for alvo, rot in re.findall(rx, liga) if (t := temporada(rot))}
        titulos = [a for a in pedidos if not arquivo(pedidos[a], lingua).exists()]
        achados = {}
        for k in range(0, len(titulos), 50):
            achados.update(lote(titulos[k:k + 50], lingua))
        for alvo, w in achados.items():
            if w != liga:   # artigo que redireciona para o da liga fica de fora
                arquivo(pedidos[alvo], lingua).write_text(w, encoding="utf-8")
        print(lingua, len(achados), "de", len(titulos), "temporadas pedidas com artigo;", "faltam:",
              sorted(pedidos[t] for t in set(titulos) - set(achados)))
