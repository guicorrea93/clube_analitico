"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Moçambique, em inglês ("Moçambola") e em português
("Campeonato Moçambicano de Futebol"), e os de cada temporada que eles ligam ("2011 Moçambola", "2020–21 Moçambola",
"Campeonato Moçambicano de Futebol de 1976"), para data/coleta/moz-1/wikipedia/. Os artigos de temporada em português
não existem (visto em 22/12/2026); os em inglês cobrem parte dos anos de 2011 em diante.

O artigo em inglês chama a edição de 2021 de "2020–21" (a de 2020 foi cancelada antes da 1ª rodada).

Uso: python coleta/moz-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "moz-1" / "wikipedia"
LIGA = {"en": "Moçambola", "pt": "Campeonato Moçambicano de Futebol"}
# rótulo da Wikipédia em inglês -> temporada do pacote (a de 2021 é a "2020–21")
ROTULO_WIKI = {"2020–21": "2021", "2020-21": "2021"}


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


def _temporada(rot: str, lingua: str) -> str | None:
    """Rótulo da lista de campeões -> temporada do pacote: "1998–99" -> "1998/99", "1999–2000" -> "1999/00"; "2020–21"
    -> "2021" (ROTULO_WIKI); os anos civis ficam."""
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
    for lingua in LIGA:
        liga = arquivo("liga", lingua).read_text(encoding="utf-8").replace("&ndash;", "–")
        # links de temporada da lista de campeões ("|[[2011 Moçambola|2011]]", "[[Campeonato Moçambicano de Futebol de
        # 1976|1976]]"): os que ligam a um artigo do campeonato com uma temporada como rótulo
        pedidos = {}
        for alvo, rot in re.findall(r"\[\[([^\]|]*(?:Moçambola|Moçambicano)[^\]|]*)\|(\d{4}(?:[–-]\d{2,4})?)\]\]", liga):
            t = _temporada(rot.strip(), lingua)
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
