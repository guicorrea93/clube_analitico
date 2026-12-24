"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Chade, em inglês ("Chad Premier League") e em francês
("Championnat du Tchad de football"), e os de temporada que existirem, para data/coleta/cha-1/wikipedia/. Não há artigo
em português (visto em 24/12/2026: sem langlink e sem resultado na busca).

Os artigos de temporada ligados pela lista de campeões ("2009 Première Division (Chad)", "2010 Première Division (Ligue
de N'Djaména)", "Championnat du Tchad de football 2011") são da liga de N'Djaména, que fica de fora (decisão do
Guilherme, 24/12/2026); o único da fase nacional ligado é o fr "Championnat du Tchad de football 2025-2026". Os títulos
"<ano> LINAFOOT (Chad)" são pedidos para os anos do pacote de 2014/15 em diante (a maior parte não existe).

Uso: python coleta/cha-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "cha-1" / "wikipedia"
LIGA = {"en": "Chad Premier League", "fr": "Championnat du Tchad de football"}
# artigos de temporada pedidos: (língua, título, temporada do pacote)
TEMPORADAS = ([("en", f"{a} LINAFOOT (Chad)", t) for a, t in ((2015, "2014/15"), (2016, "2016"), (2017, "2017"),
                                                             (2018, "2018"), (2019, "2019"), (2020, "2020"),
                                                             (2022, "2022"), (2023, "2023"), (2026, "2025/26"))]
              + [("en", f"{a} LINAFOOT", t) for a, t in ((2018, "2018"), (2019, "2019"), (2020, "2020"), (2022, "2022"),
                                                         (2023, "2023"))]
              + [("en", "2025–26 Chad Premier League", "2025/26"),
                 ("fr", "Championnat du Tchad de football 2025-2026", "2025/26")]
              + [("fr", f"Championnat du Tchad de football {a}", str(a)) for a in (2018, 2019, 2020, 2022, 2023)])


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


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    ligas = {}
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
        ligas[lingua] = arquivo("liga", lingua).read_text(encoding="utf-8")
    for lingua in LIGA:
        pedidos = {tit: t for lg, tit, t in TEMPORADAS if lg == lingua}
        achados = lote(list(pedidos), lingua)
        for tit, w in achados.items():
            if w != ligas[lingua]:   # artigo que redireciona para o da liga fica de fora
                arquivo(pedidos[tit], lingua).write_text(w, encoding="utf-8")
        print(lingua, "temporadas com artigo:", sorted(pedidos[t] for t in achados if achados[t] != ligas[lingua]),
              "; títulos que não existem:", sorted(set(pedidos) - set(achados)))
