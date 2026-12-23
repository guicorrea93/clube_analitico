"""Baixa as fontes do campeonato galês (wal-1), 1992/93 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/wal-1/):
  ogol   ogol (zerozero, "liga-pais-de-gales/248"): calendário de cada edição (OGOL_USAR em edicoes.py: 1993/94 e desde
         1999/00; as de 1994/95 a 1998/99 vêm vazias e a de 1992/93 sem datas) e a 2026/27 (para saber quem caiu em
         2025/26). Pelo id da edição (OGOL_ID: a página da competição não tem o seletor). Páginas em data/cache/ogol-wal-1/.
  rsssf  RSSSF (tablesw): campeões (walchamp.html) e a página de cada temporada (wal93.html ... wal09.html, wal2010.html
         ... wal2026.html: o ano do FIM).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1992–93 League of Wales", "2002–03 Welsh Premier League",
         "2019–20 Cymru Premier") e o artigo da liga.
  redir  os redirecionamentos dos links de clube das tabelas e das matrizes (para o cadastro, identidade 1):
         wikipedia/_redirecionamentos.json.
  espn   a ESPN ("wal.1"): o placar de cada dia de jogo do ogol desde 2010/11, com os autores dos gols
         (data/cache/espn-europa/wal.1/).
O football-data não tem o País de Gales.

Uso: python coleta/wal-1/baixar.py ogol rsssf wiki redir espn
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

from edicoes import CACHE, DADOS, OGOL_ID, OGOL_USAR, PROXIMA, TEMPORADAS, rsssf_url, wiki_titulo  # noqa: E402

UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}


def rsssf() -> None:
    d = pegar("https://www.rsssf.org/tablesw/walchamp.html", DADOS / "rsssf" / "walchamp.html", espera=2.5)
    print(f"rsssf walchamp: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS + [PROXIMA]:
        url = rsssf_url(t)
        arq = DADOS / "rsssf" / url.rsplit("/", 1)[1]
        if arq.exists():
            continue
        d = pegar(url, arq, espera=2.5, tentativas=3)
        if not d and t == "2008/09":   # (o padrão de 2008/09 não foi conferido na pesquisa: wal09 ou wal2009)
            d = pegar("https://www.rsssf.org/tablesw/wal2009.html", arq, espera=2.5, tentativas=3)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def _api(params: dict) -> dict:
    q = urllib.parse.urlencode(dict(params, format="json", formatversion=2))
    for tentativa in range(12):   # 429: espera de 60 a 120 s e tenta de novo
        try:
            req = urllib.request.Request(f"https://en.wikipedia.org/w/api.php?{q}", headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 11:
                raise
            print(f"wiki: HTTP 429, espero {60 + 10 * tentativa} s", flush=True)
            time.sleep(60 + 10 * tentativa)
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if tentativa == 11:
                raise
            time.sleep(20)
    raise RuntimeError("API da Wikipédia")


def wikitextos(titulos: list[str], espera: float = 4.0) -> dict[str, str | None]:
    """Wikitexto de vários artigos numa chamada só (20 por vez), seguindo os redirecionamentos."""
    res = {}
    for i in range(0, len(titulos), 20):
        grupo = titulos[i:i + 20]
        js = _api({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                   "titles": "|".join(grupo), "redirects": 1})["query"]
        volta = {}
        for chave in ("normalized", "redirects"):
            for x in js.get(chave, []):
                volta[x["to"]] = volta.get(x["from"], x["from"])
        for pag in js["pages"]:
            orig = volta.get(pag["title"], pag["title"])
            res[orig] = None if pag.get("missing") else pag["revisions"][0]["slots"]["main"]["content"]
        time.sleep(espera)
    return res


def wiki() -> None:
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = ["Cymru Premier", "List of Welsh football champions"] + [wiki_titulo(t) for t in TEMPORADAS]
    falta = [x for x in titulos if not (pasta / f"{x}.wiki").exists()]
    for x, txt in wikitextos(falta).items():
        if txt is None:
            print(f"wiki: não achei '{x}'", flush=True)
            continue
        (pasta / f"{x}.wiki").write_text(txt, encoding="utf-8")
        print(f"wiki {x}: {len(txt)}", flush=True)


def redir() -> None:
    """Destino de cada link de clube dos artigos (tabelas, matrizes, fichas): {link: destino ou None (link vermelho)}."""
    pasta = DADOS / "wikipedia"
    arq = pasta / "_redirecionamentos.json"
    feito = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    links = set()
    for f in pasta.glob("*.wiki"):
        txt = f.read_text(encoding="utf-8")
        for alvo in re.findall(r"\|\s*name_[^=|\s]+\s*=\s*[^\n]*?\[\[([^\]|#]+)", txt):
            links.add(alvo.strip())
        for alvo in re.findall(r"\|\s*team[12]\s*=\s*[^\n]*?\[\[([^\]|#]+)", txt):
            links.add(alvo.strip())
    falta = sorted(x for x in links if x and x[0].upper() + x[1:] not in feito and x not in feito)
    for i in range(0, len(falta), 50):
        grupo = falta[i:i + 50]
        js = _api({"action": "query", "titles": "|".join(grupo), "redirects": 1})["query"]
        norm = {x["from"]: x["to"] for x in js.get("normalized", [])}
        red = {x["from"]: x["to"] for x in js.get("redirects", [])}
        faltando = {p["title"] for p in js["pages"] if p.get("missing")}
        for x in grupo:
            n = norm.get(x, x)
            d = red.get(n, n)
            d = red.get(d, d)
            feito[x] = None if d in faltando else d
        time.sleep(3)
        print(f"redir: {min(i + 50, len(falta))} de {len(falta)}", flush=True)
    arq.write_text(json.dumps(dict(sorted(feito.items())), ensure_ascii=False, indent=0), encoding="utf-8")


def ogol(faixa: str | None = None) -> None:
    """faixa "1999-2005": só as temporadas que começam nesses anos. Inclui a 2026/27 (para saber quem caiu)."""
    from ogol import PaginaTrocada, calendario
    cache = CACHE / "ogol-wal-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in OGOL_USAR if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"wal1_{t.replace('/', '-')}.json"
        if arq.exists():
            continue
        try:
            js = calendario(OGOL_ID[t], int(t[:4]), cache)
        except PaginaTrocada as e:
            print(f"ogol {t}: {e}", flush=True)
            continue
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t} (edição {OGOL_ID[t]}): {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def espn() -> None:
    """O placar diário da ESPN ("wal.1") nos dias de jogo do ogol desde 2010/11 (a ESPN tem jogos desde 2011/12, com os
    autores dos gols; um pedido por dia)."""
    from datetime import date
    import espn as espn_
    dias = set()
    for t in TEMPORADAS:
        arq = DADOS / "ogol" / f"wal1_{t.replace('/', '-')}.json"
        if int(t[:4]) >= 2010 and arq.exists():
            dias |= {date.fromisoformat(j["data"]) for j in json.loads(arq.read_text(encoding="utf-8"))}
    js = espn_.dias("wal.1", sorted(dias), CACHE / "espn-europa")
    print(f"espn: {len(dias)} dias, {len(js)} jogos", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
