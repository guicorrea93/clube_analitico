"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da República Centro-Africana, em inglês ("Central African
Republic League") e em francês ("Championnat de République centrafricaine de football"), e os de cada temporada que eles
ligam ou que existem pelo padrão do título ("Championnat de République centrafricaine de football 2010", "... 2015-2016",
"2024–25 Central African Republic League"), para data/coleta/cta-1/wikipedia/. Não há artigo da liga em português (visto
em 24/12/2026).

Uso: python coleta/cta-1/baixar_wikipedia.py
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

PASTA = AQUI.parent.parent / "data" / "coleta" / "cta-1" / "wikipedia"
LIGA = {"en": "Central African Republic League", "fr": "Championnat de République centrafricaine de football"}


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
    """Título do artigo de temporada -> temporada do pacote: "Championnat de République centrafricaine de football 2010"
    -> "2010"; "... 2015-2016" -> "2015/16"; "2024–25 Central African Republic League" -> "2024/25"."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    m = re.search(r"(\d{4})\s*[–-]\s*(\d{2,4})", alvo)
    if m:
        t = f"{m.group(1)}/{m.group(2)[-2:]}"
    elif (m := re.search(r"\b(\d{4})\b", alvo)):
        t = m.group(1)
    else:
        return None
    return t if t in temps else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    for lingua in LIGA:
        liga = arquivo("liga", lingua).read_text(encoding="utf-8")
        alvos: dict[str, str] = {}
        for alvo in re.findall(r"\[\[([^\]|]*(?:Central African Republic League|Championnat de République centrafricaine "
                               r"de football)[^\]|]*)[|\]]", liga):
            t = temporada_do_titulo(alvo)
            if t:
                alvos[alvo] = t
        # os títulos fr pelo padrão (de 2010 em diante; nem todos existem). Os en ficam só pelos links: os títulos en pelo
        # padrão redirecionam para outra temporada ("2018–19 Central African Republic League" -> "2018 Central African
        # Republic League", que é a 2017/18) e os artigos en só copiam o topo das tabelas da RSSSF (visto em 24/12/2026)
        from edicoes import EDICOES
        for e in EDICOES:
            if e.ano_inicio >= 2010 and lingua == "fr":
                rot = e.temporada if "/" not in e.temporada else f"{e.ano_inicio}-{e.ano_fim}"
                alvos.setdefault(f"Championnat de République centrafricaine de football {rot}", e.temporada)
        titulos = list(alvos)
        achados = {}
        for k in range(0, len(titulos), 50):
            achados.update(lote(titulos[k:k + 50], lingua))
        for alvo, w in achados.items():
            if w != liga:   # artigo que redireciona para o da liga fica de fora
                arquivo(alvos[alvo], lingua).write_text(w, encoding="utf-8")
        print(lingua, len(achados), "de", len(alvos), "temporadas com artigo:", sorted(alvos[t] for t in achados),
              flush=True)
