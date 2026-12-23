"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Benin, em inglês ("Benin Premier League"), em francês
("Championnat du Bénin de football") e em português ("Campeonato Beninense de Futebol"), e os de cada temporada que eles
ligam ("2022–23 Benin Premier League", "Championnat du Bénin de football 2018-2019"), para data/coleta/ben-1/wikipedia/.

A Wikipédia en e a fr chamam a edição de janeiro a agosto de 2021 de "2020–21" / "2020-2021" (a RSSSF: "2021").
A pt está desatualizada (vai até 2023), sem fontes, e rotula pelo ano final: fica só para consulta.

Uso: python coleta/ben-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "ben-1" / "wikipedia"
LIGA = {"en": "Benin Premier League", "fr": "Championnat du Bénin de football", "pt": "Campeonato Beninense de Futebol"}
# rótulo da Wikipédia -> temporada do pacote (a de 2021 é a "2020–21" / "2020-2021")
ROTULO_WIKI = {"2020–21": "2021", "2020-21": "2021", "2020-2021": "2021"}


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
    """Rótulo da Wikipédia -> temporada do pacote: "2018–19" / "2018-2019" -> "2018/19"; "2020–21" / "2020-2021" ->
    "2021" (ROTULO_WIKI); os anos civis ficam."""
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
    for lingua in ("en", "fr"):
        liga = arquivo("liga", lingua).read_text(encoding="utf-8").replace("&ndash;", "–")
        # links de temporada ("[[2022–23 Benin Premier League|2022–23]]", "[[Championnat du Bénin de football
        # 2018-2019|2018-2019]]"): os que ligam a um artigo do campeonato com uma temporada como rótulo
        pedidos = {}
        for alvo, rot in re.findall(r"\[\[([^\]|]*(?:Benin Premier League|Championnat du Bénin)[^\]|]*)\|"
                                    r"(\d{4}(?:[–-]\d{2,4})?)\]\]", liga):
            t = temporada(rot.strip())
            if t:
                pedidos[alvo] = t
        titulos = list(pedidos)
        achados = {}
        for k in range(0, len(titulos), 50):
            achados.update(lote(titulos[k:k + 50], lingua))
        for alvo, w in achados.items():
            if w != liga:   # artigo que redireciona para o da liga fica de fora
                arquivo(pedidos[alvo], lingua).write_text(w, encoding="utf-8")
        print(lingua, len(achados), "de", len(pedidos), "temporadas com artigo;", "faltam:",
              sorted(pedidos[t] for t in set(pedidos) - set(achados)))
