"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Lesoto, em inglês ("Lesotho Premier League"), em
francês ("Championnat du Lesotho de football") e em português ("Campeonato Lesoto de Futebol"), e os de cada temporada
que eles ligam ("2015–16 Lesotho Premier League", "Championnat du Lesotho de football 2006-2007"), para
data/coleta/les-1/wikipedia/. Os artigos de temporada em inglês vão de 2015-16 em diante; os em francês, de 2006-07 em
diante (visto em 23/12/2026).

A temporada de dez/2020 a mai/2022 é a "2020–21" da Wikipédia en (a 2021/22 do pacote) e a "2020-2022" da fr.

Uso: python coleta/les-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "les-1" / "wikipedia"
LIGA = {"en": "Lesotho Premier League", "fr": "Championnat du Lesotho de football", "pt": "Campeonato Lesoto de Futebol"}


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


def temporada_do_titulo(alvo: str) -> str | None:
    """Título do artigo de temporada -> temporada do pacote: "2015–16 Lesotho Premier League" -> "2015/16";
    "Championnat du Lesotho de football 2006-2007" -> "2006/07"; a "2020–21" (en) e a "2020-2022" (fr) -> "2021/22"."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    m = re.search(r"(\d{4})\s*[–-]\s*(\d{2,4})", alvo)
    if not m:
        return None
    a0, a1 = int(m.group(1)), int(m.group(2)[-2:])
    t = "2021/22" if (a0, a1) in ((2020, 21), (2020, 22)) else f"{a0}/{a1:02d}"
    return t if t in temps else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    for lingua in ("en", "fr"):
        # os artigos de temporada ligados pelos artigos da liga (o en liga os fr de 2006-07 a 2014-15)
        pedidos: dict[str, dict[str, str]] = {"en": {}, "fr": {}}
        for lg in LIGA:
            liga = arquivo("liga", lg).read_text(encoding="utf-8")
            for alvo in re.findall(r"\[\[([^\]|]*(?:Lesotho Premier League|Championnat du Lesotho de football)[^\]|]*)[|\]]",
                                   liga):
                t = temporada_do_titulo(alvo)
                if t:
                    pedidos["fr" if alvo.startswith("Championnat") else "en"][alvo] = t
        alvos = pedidos[lingua]
        # (o artigo fr liga a temporada só pelo ano; os títulos que faltam vêm pelo padrão)
        if lingua == "fr":
            for a in range(2006, 2026):
                t = "2021/22" if a == 2020 else f"{a}/{(a + 1) % 100:02d}"
                if a != 2021:
                    alvos.setdefault(f"Championnat du Lesotho de football {a}-{a + 1 if a != 2020 else 2022}", t)
        else:
            for a in range(2015, 2026):
                if a != 2021:
                    alvos.setdefault(f"{a}–{(a + 1) % 100:02d} Lesotho Premier League", "2021/22" if a == 2020 else
                                     f"{a}/{(a + 1) % 100:02d}")
        titulos = list(alvos)
        achados = {}
        for k in range(0, len(titulos), 50):
            achados.update(lote(titulos[k:k + 50], lingua))
        liga = arquivo("liga", lingua).read_text(encoding="utf-8")
        for alvo, w in achados.items():
            if w != liga:   # artigo que redireciona para o da liga fica de fora
                arquivo(alvos[alvo], lingua).write_text(w, encoding="utf-8")
        print(lingua, len(achados), "de", len(alvos), "temporadas com artigo;", "faltam:",
              sorted({alvos[t] for t in set(alvos) - set(achados)}))
