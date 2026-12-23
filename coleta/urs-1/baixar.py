"""Baixa as fontes do campeonato soviético (urs-1), 1936 a 1991.

Fontes (cada uma numa pasta de data/coleta/urs-1/):
  rsssf  RSSSF (páginas em cp1252): campeões (tablesu/ussrchamp.html), artilheiros (tablesu/ussrtops.html) e a página de
         cada temporada (tabless/su36.html ... su91.html; su36 e su76 com as duas temporadas do ano), com a 1ª divisão
         jogo a jogo (rodada, dia e mês, autores e público) e também as divisões de baixo e a Copa (o leitor só lê a 1ª).
  wiki   Wikipédia em inglês: o artigo de cada temporada ("1936 Soviet Top League" ... "1991 Soviet Top League"; 1959 =
         "1959 Soviet Football Championship, Class A"), com as tabelas e as matrizes (#invoke), em lotes de 20 títulos.
  redir  Wikipédia: o destino dos links de clube dos artigos (redirecionamentos), para a identidade 1, em
         wikipedia/_redirecionamentos.json (lotes de 50, com espera no 429).
  ogol   ogol (zerozero, "liga-sovietica/1539"): o calendário de 1970 a 1991 (data, hora e rodada). Páginas em
         data/cache/ogol-urs-1/. As edições de 1936 a 1969 estão vazias; a de 1976 só tem a primavera.
A ESPN e o football-data não têm a liga.

Uso: python coleta/urs-1/baixar.py rsssf wiki redir ogol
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

from edicoes import CACHE, DADOS, OGOL_DESDE, OGOL_EDICAO, TEMPORADAS, rsssf_url, wiki_titulo  # noqa: E402

UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}


def rsssf() -> None:
    for nome in ("ussrchamp", "ussrtops"):
        d = pegar(f"https://www.rsssf.org/tablesu/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.5)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.5)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def _api(p: dict) -> dict:
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(p)
    for k in range(10):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 9:
                raise
            print(f"wiki: HTTP 429, espero {60 + 30 * k} s", flush=True)
            time.sleep(60 + 30 * k)
    return {}


def wiki() -> None:
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    falta = [w for w in dict.fromkeys(wiki_titulo(t) for t in TEMPORADAS) if not (pasta / f"{w}.wiki").exists()]
    for i in range(0, len(falta), 20):
        lote = falta[i:i + 20]
        d = _api({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main", "format": "json",
                  "formatversion": 2, "redirects": 1, "titles": "|".join(lote)})
        for p in d.get("query", {}).get("pages", []):
            if p.get("missing"):
                print(f"wiki: não achei '{p['title']}'", flush=True)
                continue
            (pasta / f"{p['title']}.wiki").write_text(p["revisions"][0]["slots"]["main"]["content"], encoding="utf-8")
            print(f"wiki {p['title']}", flush=True)
        time.sleep(5)


def redir() -> None:
    """O destino de cada link de clube dos artigos (só os que não estão no arquivo): {link: destino ou "" (não existe)}."""
    pasta = DADOS / "wikipedia"
    arq = pasta / "_redirecionamentos.json"
    feitos = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    links = set()
    for x in pasta.glob("*.wiki"):
        txt = x.read_text(encoding="utf-8")
        for alvo in re.findall(r"\|\s*name_[^=|\s]+\s*=\s*(?:\{\{[^{}]*\}\}\s*)*\[\[([^\]|#]+)", txt):
            alvo = alvo.strip()
            if alvo and ":" not in alvo:
                links.add(alvo[0].upper() + alvo[1:])
    falta = sorted(links - set(feitos))
    print(f"redir: {len(falta)} links por consultar", flush=True)
    for i in range(0, len(falta), 50):
        lote = falta[i:i + 50]
        d = _api({"action": "query", "format": "json", "redirects": 1, "titles": "|".join(lote)}).get("query", {})
        norm = {x["from"]: x["to"] for x in d.get("normalized", [])}
        red = {x["from"]: x["to"] for x in d.get("redirects", [])}
        pags = {p["title"]: p for p in d.get("pages", {}).values()}
        for t in lote:
            tt = norm.get(t, t)
            tt = red.get(tt, tt)
            feitos[t] = "" if "missing" in pags.get(tt, {}) else tt
        arq.write_text(json.dumps(feitos, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
        print(f"redir: {i + len(lote)} de {len(falta)}", flush=True)
        time.sleep(5)


def ogol() -> None:
    from ogol import calendario
    cache = CACHE / "ogol-urs-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    for t, ed in sorted(OGOL_EDICAO.items()):
        if int(t) < OGOL_DESDE:
            continue
        arq = pasta / f"urs1_{t}.json"
        if arq.exists():
            continue
        js = calendario(ed, int(t), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        globals()[nome]()
