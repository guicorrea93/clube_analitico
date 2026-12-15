"""Baixa as fontes do campeonato croata (cro-1), 1992 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/cro-1/):
  ogol   ogol (zerozero, "liga-croata"): calendário de cada edição, base dos jogos (o ogol chama 1992 de "1991/92").
         Páginas em data/cache/ogol-cro-1/. Inclui 2026/27 (para saber quem caiu em 2025/26).
  rsssf  RSSSF (tablesk): campeões (kroachamp.html), artilheiros (kroatops.html) e a página de cada temporada
         (kroa92.html = 1992, kroa93.html = 1992/93 ... kroa2026.html), para conferir.
  wiki   Wikipédia em inglês: artigo de cada temporada (tabelas, matriz), com os modelos, em lotes (limite de ritmo).
A ESPN não tem a liga croata (a liga "cro.1" responde 400) e o football-data também não: sem autores dos gols e cartões
por elas.

Uso: python coleta/cro-1/baixar.py ogol rsssf wiki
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

from edicoes import CACHE, DADOS, TEMPORADAS, rsssf_urls, wiki_titulo  # noqa: E402

OGOL_ROTULO = {"1992": "1991/92"}   # rótulo do ogol, quando é outro


def rotulo_ogol(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def rsssf() -> None:
    for n in ("kroachamp", "kroatops"):
        d = pegar(f"https://www.rsssf.org/tablesk/{n}.html", DADOS / "rsssf" / f"{n}.html", espera=2.0)
        print(f"rsssf {n}: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS + ["2026/27"]:
        for url in rsssf_urls(t):
            d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.0)
            if d:
                print(f"rsssf {t}: {url.rsplit('/', 1)[1]} {len(d)} bytes", flush=True)
                break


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
    padrao = r"\{\{(\d{4}(?:[–-]\d{2,4})? [\w' .–-]+? (?:table|results))\}\}"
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
    """faixa "1992-2000": só as temporadas que começam nesses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-cro-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes("liga-croata", cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"cro1_{t.replace('/', '-')}.json"
        rot = rotulo_ogol(t)
        if arq.exists() or rot not in eds:
            if rot not in eds:
                print(f"ogol: sem a edição {rot}", flush=True)
            continue
        js = calendario(eds[rot], int(rot[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
