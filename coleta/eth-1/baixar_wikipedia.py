"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Etiópia, em inglês ("Ethiopian Premier League"), em
francês ("Championnat d'Éthiopie de football") e em português ("Campeonato Etíope de Futebol"), e os de cada temporada
que o artigo em inglês liga na lista de campeões ("2008–09 Ethiopian Premier League" ... "2025–26 Ethiopian Premier
League"), para data/coleta/eth-1/wikipedia/. Os artigos de temporada só existem em inglês, de 2008/09 em diante (visto em
23/12/2026).

Uso: python coleta/eth-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "eth-1" / "wikipedia"
LIGA = {"en": "Ethiopian Premier League", "fr": "Championnat d'Éthiopie de football", "pt": "Campeonato Etíope de Futebol"}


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
    """Rótulo da lista de campeões -> temporada do pacote: "2008–09" -> "2008/09", "1999–2000" -> "1999/00"; os anos
    civis (até 1997) ficam."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    m = re.fullmatch(r"(\d{4})[–-](\d{2,4})", rot)
    t = f"{m.group(1)}/{m.group(2)[-2:]}" if m else rot
    return t if t in temps else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    liga = arquivo("liga", "en").read_text(encoding="utf-8").replace("&ndash;", "–")
    # links de temporada da lista de campeões ("|[[2008–09 Ethiopian Premier League|2008–09]]")
    pedidos = {}
    for alvo, rot in re.findall(r"\[\[(\d{4}[–-]\d{2} Ethiopian Premier League)\|(\d{4}[–-]\d{2,4})\]\]", liga):
        t = _temporada(rot.strip())
        if t:
            pedidos[alvo] = t
    titulos = [t for t in pedidos if not arquivo(pedidos[t]).exists()]
    achados = {}
    for k in range(0, len(titulos), 50):
        achados.update(lote(titulos[k:k + 50], "en"))
    for alvo, w in achados.items():
        if w != liga:   # artigo que redireciona para o da liga fica de fora
            arquivo(pedidos[alvo]).write_text(w, encoding="utf-8")
    print("en", len(achados), "de", len(titulos), "temporadas baixadas;", "faltam:",
          sorted(pedidos[t] for t in set(titulos) - set(achados)))
