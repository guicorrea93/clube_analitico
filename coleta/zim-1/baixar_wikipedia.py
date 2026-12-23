"""Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato do Zimbábue para data/coleta/zim-1/wikipedia/: em
inglês o da liga ("Zimbabwe Premier Soccer League", com a lista de artilheiros), a lista de campeões ("List of
Zimbabwean football champions": campeão e vice de 1962 em diante, 2ª fonte do campeão) e os artigos de temporada que a
lista liga ("2012 Zimbabwe Premier Soccer League" ... "2026 Zimbabwe Premier Soccer League", "2021–22 Zimbabwe Premier
Soccer League"); em francês ("Championnat du Zimbabwe de football") e em português ("Campeonato Zimbabuense de
Futebol"), as listas de campeões, só para conferir (visto em 23/12/2026: as duas dão o Dynamos em 1966, sem fonte).

Uso: python coleta/zim-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "zim-1" / "wikipedia"
ARTIGOS = {("liga", "en"): "Zimbabwe Premier Soccer League", ("lista", "en"): "List of Zimbabwean football champions",
           ("liga", "fr"): "Championnat du Zimbabwe de football", ("liga", "pt"): "Campeonato Zimbabuense de Futebol"}
# rótulo da Wikipédia em inglês -> temporada do pacote
ROTULO_WIKI = {"1998–99": "1998/99", "2021–22": "2021/22"}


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
    """Rótulo da Wikipédia -> temporada do pacote ("2021–22" -> "2021/22"; os anos civis ficam)."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    rot = rot.strip().replace("-", "–")
    t = ROTULO_WIKI.get(rot, rot)
    return t if t in temps else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for (nome, lingua), titulo in ARTIGOS.items():
        if not arquivo(nome, lingua).exists():
            arquivo(nome, lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    lista = arquivo("lista").read_text(encoding="utf-8") + arquivo("liga").read_text(encoding="utf-8")
    pedidos = {}
    for alvo, rot in re.findall(r"\[\[(\d{4}(?:[–-]\d{2})? Zimbabwe Premier Soccer League)\|?([^\]]*)\]\]", lista):
        t = temporada(rot or alvo.split()[0])
        if t:
            pedidos[alvo] = t
    titulos = sorted(pedidos)
    achados = {}
    for k in range(0, len(titulos), 50):
        achados.update(lote(titulos[k:k + 50], "en"))
    for alvo, w in achados.items():
        arquivo(pedidos[alvo]).write_text(w, encoding="utf-8")
    print(len(achados), "de", len(pedidos), "temporadas com artigo;", "faltam:",
          sorted(pedidos[t] for t in set(pedidos) - set(achados)))
