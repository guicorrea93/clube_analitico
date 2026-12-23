"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Libéria, em inglês ("LFA First Division"), em francês
("Championnat du Liberia de football") e em português ("Campeonato Liberiano de Futebol"), e os de cada temporada que o
artigo em inglês liga na lista de campeões ("[[2013–14 Liberian First Division League|2013–14]]", "[[2016 Liberian First
Division League|2016]]", "[[2023–24 LFA First Division|2023–24]]"), para data/coleta/lbr-1/wikipedia/. A maior parte dos
links de temporada antigos ("1963 Liberian Premier League" ...) não tem artigo (visto em 23/12/2026).

O artigo em inglês chama de "2012–13" a edição que a RSSSF chama de "2013" (o turno único do 1º semestre de 2013).

Uso: python coleta/lbr-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "lbr-1" / "wikipedia"
LIGA = {"en": "LFA First Division", "fr": "Championnat du Liberia de football", "pt": "Campeonato Liberiano de Futebol"}
# rótulo da Wikipédia em inglês -> temporada do pacote (a "2012–13" é a "2013" da RSSSF)
ROTULO_WIKI = {"2012–13": "2013", "2012-13": "2013"}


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
    """Rótulo da lista de campeões -> temporada do pacote: "2013–14" -> "2013/14", "2000–01" -> "2000/01"; "2012–13" ->
    "2013" (ROTULO_WIKI); os anos civis ficam."""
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
    # links de temporada da lista de campeões do artigo em inglês: os que ligam a um artigo da liga com uma temporada como
    # rótulo
    pedidos = {}
    for alvo, rot in re.findall(r"\[\[([^\]|]*(?:First Division|Premier League)[^\]|]*)\|(\d{4}(?:[–-]\d{2,4})?)\]\]",
                                liga):
        t = _temporada(rot.strip())
        if t:   # (a mesma temporada pode vir com dois títulos: "2023–24 LFA First Division" e "2023–24 Liberian ...")
            pedidos[alvo] = t
    titulos = list(pedidos)
    achados = {}
    for k in range(0, len(titulos), 50):
        achados.update(lote(titulos[k:k + 50], "en"))
    melhor: dict[str, str] = {}
    for alvo, w in achados.items():
        if w != liga and len(w) > len(melhor.get(pedidos[alvo], "")):   # o que redireciona para a liga fica de fora
            melhor[pedidos[alvo]] = w
    for t, w in melhor.items():
        arquivo(t, "en").write_text(w, encoding="utf-8")
    print("en", len(melhor), "de", len(set(pedidos.values())), "temporadas com artigo;", "faltam:",
          sorted(set(pedidos.values()) - set(melhor)))
