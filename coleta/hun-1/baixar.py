"""Baixa as fontes do campeonato húngaro (hun-1), 1901 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/hun-1/):
  ogol   ogol (zerozero, "liga-hungara"): calendário de cada edição, pelo rótulo do ogol ("1950/51"; o ogol usa rótulo de
         duas temporadas também nos campeonatos de ano civil). Páginas em data/cache/ogol-hun-1/. Inclui 2026/27.
  rsssf  RSSSF (tablesh): campeões (hongchamp.html), artilheiros (hongtops.html), páginas por década
         (honghist1900.html ... honghist1980.html) e por temporada (hong93.html ... hong09.html, hong2010.html ...).
  wiki   Wikipédia em inglês: artigo de cada temporada (títulos em wiki_titulos.json), com os modelos.
A ESPN não tem a liga húngara (a liga "hun.1" responde 400) e o football-data também não: sem autores dos gols e cartões.
O ogol só tem os jogos desde 2000/01 (antes, a página da edição vem sem jogos).

Uso: python coleta/hun-1/baixar.py ogol rsssf wiki
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import CACHE, DADOS, TEMPORADAS, wiki_titulo  # noqa: E402

RSSSF = "https://www.rsssf.org/tablesh/"


def rsssf_paginas() -> list[str]:
    res = ["hongchamp", "hongtops"] + [f"honghist{d}" for d in range(1900, 1990, 10)]
    res += [f"hong{str(a)[-2:]}" for a in range(1993, 2010)] + [f"hong{a}" for a in range(2010, 2027)]
    return res


def rsssf() -> None:
    for n in rsssf_paginas():
        d = pegar(f"{RSSSF}{n}.html", DADOS / "rsssf" / f"{n}.html", espera=2.0)
        print(f"rsssf {n}: {len(d or b'')} bytes", flush=True)


def _lote(titulos: list[str]) -> dict[str, str | None]:
    """Vários artigos num pedido só (a API aceita até 50 títulos); no 429, espera o que a Wikipédia pedir e tenta de
    novo, sem desistir cedo (o limite de ritmo vale por algumas horas depois de muitos pedidos)."""
    import time
    import urllib.error
    import urllib.parse
    import urllib.request
    q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                                "titles": "|".join(titulos), "redirects": 1, "format": "json", "formatversion": 2})
    ua = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}
    for tentativa in range(40):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://en.wikipedia.org/w/api.php?{q}", headers=ua),
                                        timeout=60) as r:
                d = json.loads(r.read())["query"]
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 39:
                raise
            time.sleep(max(int(e.headers.get("Retry-After") or 0), 60) + 30)
    nome = {x["from"]: x["to"] for x in d.get("normalized", []) + d.get("redirects", [])}
    paginas = {p["title"]: (None if p.get("missing") else p["revisions"][0]["slots"]["main"]["content"]) for p in d["pages"]}
    time.sleep(10)
    return {t: paginas.get(nome.get(nome.get(t, t), nome.get(t, t))) for t in titulos}


def wiki() -> None:
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    falta = [wiki_titulo(t) for t in TEMPORADAS if not (pasta / f"{wiki_titulo(t)}.wiki").exists()]
    for i in range(0, len(falta), 20):
        for titulo, txt in _lote(falta[i:i + 20]).items():
            if txt is None:
                print(f"wiki: não achei '{titulo}'", flush=True)
                continue
            (pasta / f"{titulo}.wiki").write_text(txt, encoding="utf-8")
            print(f"wiki {titulo}: {len(txt)}", flush=True)
    modelos = {}
    padrao = r"\{\{(\d{4}(?:[–-]\d{2,4})? [\w' .–-]+? (?:table|results))\}\}"   # "Bajnokság": \w
    for t in TEMPORADAS:
        arq = pasta / f"{wiki_titulo(t)}.wiki"
        if arq.exists():
            for k, mod in enumerate(dict.fromkeys(re.findall(padrao, arq.read_text(encoding="utf-8"))), 1):
                destino = pasta / f"{wiki_titulo(t)} (tabela {k}).wiki"
                if not destino.exists():
                    modelos[f"Template:{mod}"] = destino
    nomes = list(modelos)
    for i in range(0, len(nomes), 20):
        for titulo, txt in _lote(nomes[i:i + 20]).items():
            if txt:
                modelos[titulo].write_text(txt, encoding="utf-8")
                print(f"wiki {titulo}: {len(txt)}", flush=True)


def ogol(faixa: str | None = None) -> None:
    """faixa "1933-1960": só as edições que começam nesses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-hun-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes("liga-hungara", cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for rot in sorted((r for r in eds if int(ini) <= int(r[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"hun1_{rot.replace('/', '-')}.json"
        if arq.exists():
            continue
        js = calendario(eds[rot], int(rot[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {rot}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
