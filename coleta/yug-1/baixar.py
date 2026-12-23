"""Baixa as fontes do campeonato iugoslavo (yug-1), 1923 a 1991/92.

Fontes (cada uma numa pasta de data/coleta/yug-1/):
  rsssf  RSSSF (páginas em ISO-8859-2): campeões (tablesj/joegchamp.html), artilheiros (joegtops.html), tabelas finais
         (joeghist.html) e a página de cada temporada (tabless/shs23.html, tablesj/joeg24.html ... joeg92.html; não há
         joeg88 nem joeg89).
  wiki   Wikipédia em inglês: o artigo de cada temporada ("1923 Yugoslav Football Championship", "1945 Yugoslav Football
         Tournament", "1946–47 Yugoslav First League"), com a tabela e a matriz (#invoke, sem modelos separados), e o artigo
         da liga ("Yugoslav First League", com os campeões). O 1945/46 não tem artigo.
  redir  Wikipédia: o destino dos links de clube dos artigos (redirecionamentos), para a identidade 1, em
         wikipedia/_redirecionamentos.json.
O ogol ("liga-jugoslava") só mostra o vencedor de cada edição, sem jogos; a ESPN e o football-data não têm a liga.

Uso: python coleta/yug-1/baixar.py rsssf wiki redir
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
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import DADOS, TEMPORADAS, rsssf_url, wiki_titulo  # noqa: E402


def rsssf() -> None:
    for nome in ("joegchamp", "joegtops", "joeghist"):
        d = pegar(f"https://www.rsssf.org/tablesj/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.5)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.5)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    for titulo in ["Yugoslav First League"] + [wiki_titulo(t) for t in TEMPORADAS if wiki_titulo(t)]:
        arq = pasta / f"{titulo}.wiki"
        if arq.exists():
            continue
        txt = wikitexto("en", titulo, espera=3.0)
        if txt is None:
            print(f"wiki: não achei '{titulo}'", flush=True)
            continue
        arq.write_text(txt, encoding="utf-8")
        print(f"wiki {titulo}: {len(txt)}", flush=True)


def _api(titulos: list[str]) -> dict:
    p = {"action": "query", "format": "json", "redirects": 1, "titles": "|".join(titulos)}
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(p)
    for k in range(8):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas)"})
            return json.load(urllib.request.urlopen(r, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 7:
                raise
            print(f"redir: HTTP 429, espero {60 + 30 * k} s", flush=True)
            time.sleep(60 + 30 * k)
    return {}


def redir() -> None:
    """O destino de cada link [[...]] dos artigos (só os que não estão no arquivo): {link: destino ou "" (não existe)}."""
    pasta = DADOS / "wikipedia"
    arq = pasta / "_redirecionamentos.json"
    feitos = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    # (só os links que podem ser de clube: os das tabelas e das matrizes, e os que têm a sigla ou o nome de um clube)
    clube = re.compile(r"\b(FK|NK|SK|HŠK|HAŠK|JŠK|ŠK|AŠK|ASK|SAŠK|BSK|OFK|HNK|GNK|KF|ND|FC|ŽAK|NAK|BASK|SSK|RSK|SAND|PSK|"
                       r"Građanski|Concordia|Jugoslavija|Slavija|Hajduk|Ilirija|Primorje|Vojvodina|Bačka|Red Star|Partizan|"
                       r"Ponziana|Krajišnik|Viktorija|Sparta|Soko|Jedinstvo|Ljubljana|Bata|Mačva|Obilić|Segesta|Sinđelić|"
                       r"Radnički|Crnogorac|Tri Zvezde|Somborski|Pobeda|Jug)\b")
    links = set()
    for x in pasta.glob("*.wiki"):
        txt = x.read_text(encoding="utf-8")
        cand = re.findall(r"\|\s*name_[^=|\s]+\s*=\s*\[\[([^\]|#]+)", txt)
        cand += [a for a in re.findall(r"\[\[([^\]|#]+)", txt) if clube.search(a)]
        for alvo in cand:
            alvo = alvo.strip()
            if alvo and ":" not in alvo and not re.match(r"^\d", alvo):
                links.add(alvo[0].upper() + alvo[1:])
    falta = sorted(links - set(feitos))
    print(f"redir: {len(falta)} links por consultar", flush=True)
    for i in range(0, len(falta), 50):
        lote = falta[i:i + 50]
        d = _api(lote).get("query", {})
        norm = {x["from"]: x["to"] for x in d.get("normalized", [])}
        red = {x["from"]: x["to"] for x in d.get("redirects", [])}
        pags = {p["title"]: p for p in d.get("pages", {}).values()}
        for t in lote:
            tt = norm.get(t, t)
            tt = red.get(tt, tt)
            feitos[t] = "" if "missing" in pags.get(tt, {}) else tt
        arq.write_text(json.dumps(feitos, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
        print(f"redir: {i + len(lote)} de {len(falta)}", flush=True)
        time.sleep(4)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        globals()[nome]()
