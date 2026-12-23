"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Ruanda, em inglês ("Rwanda Premier League"), em
francês ("Championnat du Rwanda de football") e em português ("Campeonato Ruandês de Futebol"), e os de cada temporada
que a lista de campeões do artigo em inglês liga ("2011–12 Rwanda National Football League", "2017–18 Rwanda Premier
League"), para data/coleta/rwa-1/wikipedia/. Os artigos de temporada em inglês cobrem os anos de 2011/12 em diante
(alguns são só o redirecionamento para o da liga, e ficam de fora).

Uso: python coleta/rwa-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "rwa-1" / "wikipedia"
LIGA = {"en": "Rwanda Premier League", "fr": "Championnat du Rwanda de football", "pt": "Campeonato Ruandês de Futebol"}
# rótulo da Wikipédia em inglês -> temporada do pacote (o "1990" do en é a 1989/90 da RSSSF)
ROTULO_WIKI = {"1990": "1989/90"}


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
    """Rótulo da lista de campeões do en -> temporada do pacote: "2011–12" -> "2011/12"; "1990" -> "1989/90"
    (ROTULO_WIKI); os anos civis ficam."""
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
    liga = arquivo("liga", "en").read_text(encoding="utf-8").replace("&ndash;", "–")
    # links de temporada da lista de campeões ("*[[2011–12 Rwanda National Football League|2011–12]] : ..."): os que
    # ligam a um artigo da liga com uma temporada como rótulo
    pedidos = {}
    for alvo, rot in re.findall(r"\[\[([^\]|]*Rwanda[^\]|]*)\|(\d{4}(?:[–-]\d{2,4})?)\]\]", liga):
        t = _temporada(rot.strip())
        if t:
            pedidos[alvo] = t
    titulos = list(pedidos)
    achados = {}
    for k in range(0, len(titulos), 50):
        achados.update(lote(titulos[k:k + 50], "en"))
    for alvo, w in achados.items():
        if w != liga and not w.lstrip().upper().startswith("#REDIRECT"):   # redirecionamento para a liga fica de fora
            arquivo(pedidos[alvo], "en").write_text(w, encoding="utf-8")
    print("en", len(achados), "de", len(pedidos), "temporadas com artigo;", "faltam:",
          sorted(pedidos[t] for t in set(pedidos) - set(achados)))
