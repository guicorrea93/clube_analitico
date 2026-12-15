"""Baixa da Wikipédia em inglês (wikitexto, pela API) o artigo da liga ("Ligue 1 (Ivory Coast)") e o de cada temporada
("2019–20 Ligue 1 (Ivory Coast)", "2008 Côte d'Ivoire Premier Division"), para data/coleta/civ-1/wikipedia/. Os artigos de
temporada trazem a tabela final: é a terceira fonte quando a tabela da RSSSF e os jogos não fecham.

Os artigos são pedidos em lote (até 50 títulos por pedido, com os redirecionamentos), para não esbarrar no limite de ritmo.

Uso: python coleta/civ-1/baixar_wikipedia.py
"""
from __future__ import annotations

import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from wikipedia import UA, wikitexto  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "civ-1" / "wikipedia"


def arquivo(temporada: str) -> Path:
    return PASTA / f"en_{temporada.replace('/', '-')}.txt"


def lote(titulos: list[str]) -> dict[str, str]:
    """{título pedido: wikitexto} dos que existem (seguindo os redirecionamentos)."""
    q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                                "titles": "|".join(titulos), "redirects": 1, "format": "json", "formatversion": 2})
    for tentativa in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://en.wikipedia.org/w/api.php?{q}", headers=UA),
                                        timeout=60) as r:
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
    for nome, titulo in (("liga", "Ligue 1 (Ivory Coast)"),):
        if not arquivo(nome).exists():
            arquivo(nome).write_text(wikitexto("en", titulo) or "", encoding="utf-8")
    pedidos = {}
    from edicoes import EDICOES
    ligas = ("Ligue 1 (Ivory Coast)", "Côte d'Ivoire Premier Division", "Ivorian Premier Division", "Ivory Coast Premier Division")
    for e in EDICOES:
        if e.ano_inicio == e.ano_fim:
            rotulos = [str(e.ano_inicio), f"{e.ano_inicio - 1}–{e.ano_inicio % 100:02d}"]   # "2021" = "2020–21"
        else:
            yy = str(e.ano_fim)[-2:]
            rotulos = [f"{e.ano_inicio}–{yy}", f"{e.ano_inicio}–{e.ano_fim}"]
        for r in rotulos:
            for liga in ligas:
                pedidos[f"{r} {liga}"] = e.temporada
    achados: dict[str, str] = {}
    titulos = list(pedidos)
    for k in range(0, len(titulos), 50):
        for t, w in lote(titulos[k:k + 50]).items():
            achados.setdefault(pedidos[t], w)
    liga = arquivo("liga").read_text(encoding="utf-8")
    for temp in sorted(set(pedidos.values())):
        # artigo de temporada que redireciona para o artigo da liga (tabela de todos os tempos): fica vazio
        w = achados.get(temp, "")
        arquivo(temp).write_text("" if w == liga else w, encoding="utf-8")
    print(len(achados), "de", len(set(pedidos.values())), "temporadas com artigo;", "faltam:",
          sorted(set(pedidos.values()) - set(achados)))
