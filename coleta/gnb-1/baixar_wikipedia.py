"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Guiné-Bissau, em inglês e em português ("Campeonato
Nacional da Guiné-Bissau") e em francês ("Championnat de Guinée-Bissau de football"), e os de cada temporada que o
artigo em inglês liga ("2003–04 First Division (Guinea-Bissau)", "2018–19 Campeonato Nacional da Guiné-Bissau"), para
data/coleta/gnb-1/wikipedia/. Os artigos de temporada só cobrem alguns anos (visto em 23/12/2026).

A lista do artigo em inglês rotula pelo ano do fim até 1986 ("1975" é a 1974/75, como a lista da RSSSF) e liga o artigo
"2017–18" com o rótulo "2016–17" (o link fica com o 2017/18).

Uso: python coleta/gnb-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "gnb-1" / "wikipedia"
LIGA = {"en": "Campeonato Nacional da Guiné-Bissau", "pt": "Campeonato Nacional da Guiné-Bissau",
        "fr": "Championnat de Guinée-Bissau de football"}
# título de artigo de temporada com o ano civil: o "2006 First Division (Guinea-Bissau)" é a 2005/06 (a lista o rotula
# "2005–06")
ROTULO_ARTIGO = {"2006": "2005/06"}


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
    """Rótulo da lista de campeões do artigo em inglês -> temporada do pacote: "1975" ... "1986" -> "1974/75" ...
    "1985/86" (o ano do fim); "1986–87" -> "1986/87"; os anos civis de 1993 em diante ficam ("1993", "2013")."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    rot = rot.strip()
    if re.fullmatch(r"\d{4}", rot) and int(rot) <= 1986:
        t = f"{int(rot) - 1}/{rot[2:]}"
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
    # links de temporada da lista de campeões ("*[[2003–04 First Division (Guinea-Bissau)|2003–04]] : ..."): o rótulo é o
    # do próprio título do artigo (o "2016–17" da lista liga o artigo "2017–18")
    pedidos = {}
    for alvo, _rot in re.findall(r"\[\[((\d{4}(?:[–-]\d{2})?) [^\]|]*(?:Guinea-Bissau|Guiné-Bissau)[^\]|]*)\|[^\]]*\]\]", liga):
        t = ROTULO_ARTIGO.get(_rot) or temporada(_rot)
        if t:
            pedidos[alvo] = t
    achados = lote(list(pedidos), "en") if pedidos else {}
    for alvo, w in achados.items():
        if w != liga:
            arquivo(pedidos[alvo], "en").write_text(w, encoding="utf-8")
    print("en", len(achados), "de", len(pedidos), "temporadas com artigo:", sorted(pedidos[a] for a in achados),
          "faltam:", sorted(pedidos[t] for t in set(pedidos) - set(achados)))
