"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Seicheles, em inglês ("Seychelles Premier League"),
francês ("Championnat des Seychelles de football") e português ("Campeonato Seichelense de Futebol"), e os artigos de
temporada que a lista de campeões do artigo em francês liga ("Championnat des Seychelles de football 1988",
"Championnat des Seychelles de football 2019-2020"), para data/coleta/sey-1/wikipedia/. A lista do artigo em inglês
não liga artigos de temporada (visto em 24/12/2026).

O artigo em francês rotula as temporadas de duas metades por extenso ("2019-2020"); viram as do pacote ("2019/20").

Uso: python coleta/sey-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "sey-1" / "wikipedia"
LIGA = {"en": "Seychelles Premier League", "fr": "Championnat des Seychelles de football",
        "pt": "Campeonato Seichelense de Futebol"}
# rótulo da Wikipédia -> temporada do pacote, quando as regras não casam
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
    """Rótulo da lista de campeões -> temporada do pacote: "2019-2020" -> "2019/20"; os anos civis ficam."""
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
    liga = arquivo("liga", "fr").read_text(encoding="utf-8").replace("&ndash;", "–")
    # links de temporada da lista de campeões ("*[[Championnat des Seychelles de football 1988|1988]] : ...")
    pedidos = {}
    for alvo, rot in re.findall(r"\[\[(Championnat des Seychelles de football [^\]|]*)\|(\d{4}(?:[–-]\d{2,4})?)\]\]", liga):
        t = _temporada(rot.strip())
        if t:
            pedidos[alvo] = t
    titulos = list(pedidos)
    achados = {}
    for k in range(0, len(titulos), 50):
        achados.update(lote(titulos[k:k + 50], "fr"))
    for alvo, w in achados.items():
        if w != liga:   # artigo que redireciona para o da liga fica de fora
            arquivo(pedidos[alvo], "fr").write_text(w, encoding="utf-8")
    print("fr", len(achados), "de", len(pedidos), "temporadas com artigo;", "faltam:",
          sorted(pedidos[t] for t in set(pedidos) - set(achados)))
