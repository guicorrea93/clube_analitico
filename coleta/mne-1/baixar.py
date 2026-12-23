"""Baixa as fontes do campeonato montenegrino (mne-1), 2006/07 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/mne-1/):
  ogol   ogol (zerozero, "liga-montenegrina", competição 198): calendário de cada edição pelo id (OGOL_ID em edicoes.py),
         com os jogos desde 2006/07. Páginas em data/cache/ogol-mne-1/. Inclui 2026/27 (para saber quem caiu em 2025/26).
  rsssf  RSSSF: campeões (tablesm/montegchamp.html), artilheiros (tablesm/montegtops.html) e a página de cada temporada
         (tablesm/monteg07.html, monteg08.html, monteg09.html, monteg2010.html ... monteg2026.html).
  wiki   Wikipédia em inglês: artigo de cada temporada ("2006–07 Montenegrin First League" ... "2025–26 ..."), com as
         tabelas no próprio artigo, e o de 2026/27 (quem subiu). Em lotes pela API (até 40 títulos por chamada), com
         espera longa no erro 429.
A ESPN ("mne.1", "mon.1" e "mng.1" respondem HTTP 400) e o football-data não têm a liga montenegrina.

Uso: python coleta/mne-1/baixar.py ogol rsssf wiki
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
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import CACHE, DADOS, OGOL_ID, TEMPORADAS, rsssf_url, wiki_titulo  # noqa: E402

UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}


def rsssf() -> None:
    for nome in ("montegchamp", "montegtops"):
        d = pegar(f"https://www.rsssf.org/tablesm/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.5)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.5)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def _lote(titulos: list[str]) -> dict[str, str | None]:
    """O wikitexto de até 40 títulos numa chamada só (com os redirecionamentos); no 429, espera 60, 120, 180 s..."""
    q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                                "titles": "|".join(titulos), "redirects": 1, "format": "json", "formatversion": 2})
    for tentativa in range(8):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://en.wikipedia.org/w/api.php?{q}", headers=UA),
                                        timeout=60) as r:
                d = json.loads(r.read())["query"]
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 7:
                raise
            time.sleep(max(int(e.headers.get("Retry-After") or 0), 60 * (tentativa + 1)))
    ida = {x["from"]: x["to"] for x in d.get("redirects", [])}
    paginas = {p["title"]: (None if p.get("missing") else p["revisions"][0]["slots"]["main"]["content"])
               for p in d["pages"]}
    time.sleep(3)
    return {t: paginas.get(ida.get(t, t)) for t in titulos}


def wiki() -> None:
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = [wiki_titulo(t) for t in TEMPORADAS + ["2026/27"]]
    faltam = [x for x in titulos if not (pasta / f"{x}.wiki").exists()]
    for i in range(0, len(faltam), 40):
        for titulo, txt in _lote(faltam[i:i + 40]).items():
            if txt is None:
                print(f"wiki: não achei '{titulo}'", flush=True)
                continue
            (pasta / f"{titulo}.wiki").write_text(txt, encoding="utf-8")
            print(f"wiki {titulo}: {len(txt)}", flush=True)
    # (os modelos de tabela, se algum artigo os usar: "{{2006–07 Montenegrin First League table}}")
    padrao = r"\{\{(\d{4}(?:[–-]\d{2,4})? [A-Za-z' .-]+? (?:table|results))\}\}"
    mods = {}
    for titulo in titulos:
        arq = pasta / f"{titulo}.wiki"
        if arq.exists():
            for i, mod in enumerate(dict.fromkeys(re.findall(padrao, arq.read_text(encoding="utf-8"))), 1):
                if not (pasta / f"{titulo} (tabela {i}).wiki").exists():
                    mods[f"Template:{mod}"] = pasta / f"{titulo} (tabela {i}).wiki"
    nomes = list(mods)
    for i in range(0, len(nomes), 40):
        for mod, txt in _lote(nomes[i:i + 40]).items():
            if txt:
                mods[mod].write_text(txt, encoding="utf-8")
                print(f"wiki {mod}: {len(txt)}", flush=True)


def ogol() -> None:
    from ogol import calendario
    cache = CACHE / "ogol-mne-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "edicoes.json").write_text(json.dumps(OGOL_ID, indent=0, ensure_ascii=False), encoding="utf-8")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if t in OGOL_ID), reverse=True):
        arq = pasta / f"mne1_{t.replace('/', '-')}.json"
        if arq.exists():
            continue
        js = calendario(OGOL_ID[t], int(t[:4]), cache)
        # (o ogol às vezes devolve outra competição: calendario já confere o id da edição no link canônico; aqui, o nome
        # da liga na 1ª página)
        p1 = (cache / f"calendario_{int(t[:4])}_{OGOL_ID[t]}_p1.html").read_text(encoding="utf-8", errors="ignore")
        if "Montenegr" not in p1:
            raise SystemExit(f"ogol {t}: a página não é da liga montenegrina")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
