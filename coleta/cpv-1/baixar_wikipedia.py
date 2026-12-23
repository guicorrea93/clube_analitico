"""Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato de Cabo Verde, em inglês ("Cape Verdean Football
Championship"), em português ("Campeonato Cabo-Verdiano de Futebol") e em francês ("Championnat du Cap-Vert de
football"), a lista de artilheiros em inglês ("List of Cape Verdean league top scorers") e os artigos de temporada em
inglês que a lista de campeões liga ("1999 Cape Verdean Football Championships" ... "2026 Cape Verdean Football
Championships"), para data/coleta/cpv-1/wikipedia/.

A lista em inglês rotula pelo ano civil, como o pacote; a linha de 2026 vem com o rótulo "2025" (erro de digitação), mas
o link é o do artigo de 2026: vale o ano do link.

Uso: python coleta/cpv-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "cpv-1" / "wikipedia"
LIGA = {"en": "Cape Verdean Football Championship", "pt": "Campeonato Cabo-Verdiano de Futebol",
        "fr": "Championnat du Cap-Vert de football"}
ARTILHEIROS = ("en", "List of Cape Verdean league top scorers")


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
    if not arquivo("artilheiros").exists():
        arquivo("artilheiros").write_text(wikitexto(*ARTILHEIROS) or "", encoding="utf-8")
    liga = arquivo("liga", "en").read_text(encoding="utf-8")
    # links de temporada da lista de campeões ("*[[1999 Cape Verdean Football Championships|1999]] : ..."): o ano é o do
    # título do artigo
    pedidos = {alvo: ano for alvo, ano in re.findall(r"\[\[((\d{4}) Cape Verdean Football Championships?)\|", liga)
               if ano in temps}
    titulos = list(pedidos)
    achados = {}
    for k in range(0, len(titulos), 50):
        achados.update(lote(titulos[k:k + 50], "en"))
    for alvo, w in achados.items():
        if w != liga:   # artigo que redireciona para o da liga fica de fora
            arquivo(pedidos[alvo], "en").write_text(w, encoding="utf-8")
    print("en", len(achados), "de", len(pedidos), "temporadas com artigo;", "faltam:",
          sorted(pedidos[t] for t in set(pedidos) - set(achados)))
