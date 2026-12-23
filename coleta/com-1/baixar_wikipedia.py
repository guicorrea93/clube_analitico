"""Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato de Comores, em inglês ("Comoros Premier League"), em
francês ("Championnat des Comores de football") e em português ("Campeonato Comorense de Futebol"), e os artigos de
temporada em inglês que a lista de campeões liga ("2016 Comoros Premier League" ... "2025–26 Comoros Premier League"),
para data/coleta/com-1/wikipedia/.

A lista em inglês ("Previous winners") e a em francês ("Palmarès") usam os rótulos da RSSSF (duas metades até 2003/04,
ano civil de 2005 a 2019, duas metades de 2019/20 em diante), com o travessão ("2019–20", "1979-1980").

Uso: python coleta/com-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "com-1" / "wikipedia"
LIGA = {"en": "Comoros Premier League", "fr": "Championnat des Comores de football",
        "pt": "Campeonato Comorense de Futebol"}


def rotulo(wiki: str) -> str:
    """Rótulo da Wikipédia ("2019–20", "1979-1980", "2016") -> temporada do pacote ("2019/20", "1979/80", "2016")."""
    wiki = wiki.replace("–", "-").replace("—", "-").strip()
    m = re.fullmatch(r"(\d{4})-(\d{2}|\d{4})", wiki)
    return f"{m.group(1)}/{m.group(2)[-2:]}" if m else wiki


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
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    liga = arquivo("liga", "en").read_text(encoding="utf-8")
    # links de temporada da lista de campeões ("*[[2016 Comoros Premier League|2016]] : ...")
    pedidos = {alvo: rotulo(r) for alvo, r in re.findall(r"\[\[((\d{4}(?:[–-]\d{2})?) Comoros Premier League)\|", liga)
               if rotulo(r) in temps}
    titulos = list(pedidos)
    achados = {}
    for k in range(0, len(titulos), 50):
        achados.update(lote(titulos[k:k + 50], "en"))
    for alvo, w in achados.items():
        if w != liga:   # artigo que redireciona para o da liga fica de fora
            arquivo(pedidos[alvo], "en").write_text(w, encoding="utf-8")
    print("en", len(achados), "de", len(pedidos), "temporadas com artigo;", "faltam:",
          sorted(pedidos[t] for t in set(pedidos) - set(achados)))
