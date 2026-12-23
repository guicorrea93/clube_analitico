"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Togo, em inglês ("Togolese Championnat National"), em
francês ("Championnat du Togo de football") e em português ("Campeonato Togolês de Futebol"), e os de cada temporada que
o artigo em inglês liga ("2016–17 Togolese Championnat National", ...), para data/coleta/tog-1/wikipedia/. Em
22/12/2026 só havia artigo de temporada em inglês para 2016–17, 2017–18, 2018–19 e 2022–23.

O artigo em inglês chama a 1980/81 de "1981" e a 2021 de "2020–21" (ROTULO_WIKI).

Uso: python coleta/tog-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "tog-1" / "wikipedia"
LIGA = {"en": "Togolese Championnat National", "fr": "Championnat du Togo de football",
        "pt": "Campeonato Togolês de Futebol"}
# rótulo da Wikipédia em inglês -> temporada do pacote
ROTULO_WIKI = {"1981": "1980/81", "2020–21": "2021", "2020-21": "2021"}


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
    """Rótulo da lista de campeões do artigo em inglês -> temporada do pacote: "2003–04" -> "2003/04"; "1981" ->
    "1980/81" e "2020–21" -> "2021" (ROTULO_WIKI); os anos civis ficam."""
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
    # links de temporada da lista de campeões ("|[[2016–17 Togolese Championnat National|2016–17]]")
    pedidos = {}
    for alvo, rot in re.findall(r"\[\[([^\]|]*Togolese Championnat National[^\]|]*)\|(\d{4}(?:[–-]\d{2,4})?)\]\]", liga):
        t = temporada(rot)
        if t:
            pedidos[alvo] = t
    achados = lote(list(pedidos), "en") if pedidos else {}
    for alvo, w in achados.items():
        if w != liga:
            arquivo(pedidos[alvo], "en").write_text(w, encoding="utf-8")
    print("en", len(achados), "de", len(pedidos), "temporadas com artigo:", sorted(pedidos[a] for a in achados))
