"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Namíbia e os de cada temporada que eles ligam, para
data/coleta/nam-1/wikipedia/:
- en "Namibia Premier League" (a lista "Previous champions" de 1990 a 2018–19, a "Most titles" e a "Top goalscorers"
  de 2001–02 a 2018–19) e en "Namibia Premiership" (a tabela "Champions" de 2022–23 em diante, com o vice e o
  artilheiro);
- fr "Championnat de Namibie de football" (a lista "Palmarès" de 1991 a 2025/26);
- pt "Campeonato Namibiano de Futebol" (marcado "sem fontes" e desatualizado: só para registro das divergências);
- os artigos de temporada ligados pelas listas ("2014-15 Namibia Premier League", "2022–23 Namibia Premier Football
  League", "Championnat de Namibie de football 1997-1998"), que dão as tabelas (3ª fonte).

Uso: python coleta/nam-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "nam-1" / "wikipedia"
# arquivo -> (língua, título)
LIGA = {"liga": ("en", "Namibia Premier League"), "premiership": ("en", "Namibia Premiership"),
        "liga_fr": ("fr", "Championnat de Namibie de football"), "liga_pt": ("pt", "Campeonato Namibiano de Futebol")}


def arquivo(temporada: str, lingua: str = "en") -> Path:
    """Arquivo do artigo: "liga", "premiership", "liga_fr", "liga_pt" ou a temporada ("1997/98" -> en_1997-98.txt)."""
    if temporada in LIGA:
        return PASTA / f"{temporada}.txt"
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
    """Rótulo da lista -> temporada do pacote: "2014-15", "2014–15", "2014/15" -> "2014/15"; "1997-1998" -> "1997/98";
    os anos civis ficam."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    m = re.fullmatch(r"(\d{4})\s*[–/-]\s*(\d{2,4})", rot.strip())
    t = f"{m.group(1)}/{m.group(2)[-2:]}" if m else rot.strip()
    return t if t in temps else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for nome, (lingua, titulo) in LIGA.items():
        if not arquivo(nome).exists():
            arquivo(nome).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    for nome, lingua in (("liga", "en"), ("premiership", "en"), ("liga_fr", "fr")):
        liga = arquivo(nome).read_text(encoding="utf-8").replace("&ndash;", "–")
        # links de temporada das listas ("[[2014-15 Namibia Premier League|2014-15]]", "[[2022–23 Namibia Premier
        # Football League|2022–23]]", "[[Championnat de Namibie de football 1997-1998|1997/98]]")
        pedidos = {}
        for alvo, rot in re.findall(r"\[\[([^\]|]*(?:Namibia Prem|Namibie)[^\]|]*)\|(\d{4}(?:\s*[–/-]\s*\d{2,4})?)\]\]", liga):
            t = _temporada(rot)
            if t:
                pedidos[alvo] = t
        titulos = list(pedidos)
        achados = {}
        for k in range(0, len(titulos), 50):
            achados.update(lote(titulos[k:k + 50], lingua))
        for alvo, w in achados.items():
            if w != liga and not arquivo(pedidos[alvo], lingua).exists():   # (o que redireciona para a liga fica de fora)
                arquivo(pedidos[alvo], lingua).write_text(w, encoding="utf-8")
        print(nome, len(achados), "de", len(pedidos), "temporadas com artigo;", "faltam:",
              sorted(pedidos[t] for t in set(pedidos) - set(achados)))
