"""Baixa as fontes do campeonato norte-irlandês (nir-1), 1890/91 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/nir-1/):
  ogol   ogol (zerozero, "liga-norte-irlandesa/264"): calendário de cada edição (os jogos só desde 2003/04), e 2026/27
         (para saber quem caiu). Páginas em data/cache/ogol-nir-1/. As edições pelo id (OGOL_ID em edicoes.py: a página
         da competição não tem o seletor).
  rsssf  RSSSF (tablesn): campeões (nilchamp.html), artilheiros (niltops.html), as tabelas finais de 1890/91 a 1997/98
         (nilhist.html) e a página de cada temporada que existe (nil78.html ... nil99.html, nil00.html ... nil09.html,
         nil2010.html ... nil2026.html; 404 nas outras).
  wiki   Wikipédia em inglês: o artigo de cada temporada ("1890–91 Irish League", "2008–09 IFA Premiership", "2013–14
         NIFL Premiership"), com as tabelas e as matrizes; e os redirecionamentos dos links dos clubes (redirecionamentos.json).
  espn   ESPN ("nir.1"): jogos com gols, de 2008/09 a 2025/26 (a API só responde um dia por vez: os dias do ogol).

Uso: python coleta/nir-1/baixar.py rsssf wiki redir ogol espn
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

from edicoes import (CACHE, DADOS, ESPN_DESDE, OGOL_ID, PROXIMA, TEMPORADAS, ano_inicio, rsssf_url,  # noqa: E402
                     wiki_titulo)

UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}


def rsssf() -> None:
    for nome in ("nilchamp", "niltops", "nilhist"):
        d = pegar(f"https://www.rsssf.org/tablesn/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.5, tentativas=2)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    # (as páginas de dois dígitos de antes de 1950 seriam as dos anos 1990: só de 1950/51 em diante)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS if ano_inicio(t) >= 1950):
        arq = DADOS / "rsssf" / url.rsplit("/", 1)[1]
        if arq.exists() or (DADOS / "rsssf" / "404.txt").exists() and url in (DADOS / "rsssf" / "404.txt").read_text():
            continue
        d = pegar(url, arq, espera=2.5, tentativas=2)
        if d is None:   # (a lista dos que não existem, para não pedir de novo)
            with open(DADOS / "rsssf" / "404.txt", "a", encoding="utf-8") as f:
                f.write(url + "\n")
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def _api(params: dict) -> dict:
    """Uma chamada da API da Wikipédia; no HTTP 429, espera de 60 a 195 s e tenta de novo (até 10 vezes)."""
    q = urllib.parse.urlencode(params)
    for tentativa in range(10):
        try:
            req = urllib.request.Request(f"https://en.wikipedia.org/w/api.php?{q}", headers=UA)
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code != 429 or tentativa == 9:
                raise
            print(f"wiki: HTTP 429, espero {60 + 15 * tentativa} s", flush=True)
            time.sleep(60 + 15 * tentativa)
    raise RuntimeError("inalcançável")


def wikitextos(titulos: list[str], espera: float = 4.0) -> dict[str, str | None]:
    """Wikitexto de vários artigos numa chamada só da API (até 20 por vez), seguindo os redirecionamentos: {título pedido:
    texto ou None}."""
    res = {}
    for i in range(0, len(titulos), 20):
        grupo = titulos[i:i + 20]
        js = _api({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main", "titles": "|".join(grupo),
                   "redirects": 1, "format": "json", "formatversion": 2})["query"]
        volta = {}
        for chave in ("normalized", "redirects"):
            for x in js.get(chave, []):
                volta[x["to"]] = volta.get(x["from"], x["from"])
        for pag in js["pages"]:
            orig = volta.get(pag["title"], pag["title"])
            res[orig] = None if pag.get("missing") else pag["revisions"][0]["slots"]["main"]["content"]
        time.sleep(espera)
    return res


PADRAO_MODELO = r"\{\{(\d{4}(?:[–-]\d{2,4})? [A-Za-z' .&-]+? (?:table|results))\}\}"


def wiki() -> None:
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = ["NIFL Premiership", "List of Northern Ireland football champions"] + [wiki_titulo(t) for t in TEMPORADAS]
    falta = [x for x in titulos if not (pasta / f"{x}.wiki").exists()]
    for x, txt in wikitextos(falta).items():
        if txt is None:
            print(f"wiki: não achei '{x}'", flush=True)
            continue
        (pasta / f"{x}.wiki").write_text(txt, encoding="utf-8")
        print(f"wiki {x}: {len(txt)}", flush=True)
    # os modelos de tabela e de resultados chamados no artigo, se houver ("{{2025–26 NIFL Premiership table}}")
    pedidos = {}
    for t in TEMPORADAS:
        titulo = wiki_titulo(t)
        arq = pasta / f"{titulo}.wiki"
        if not arq.exists():
            continue
        for i, mod in enumerate(dict.fromkeys(re.findall(PADRAO_MODELO, arq.read_text(encoding="utf-8"))), 1):
            if not (pasta / f"{titulo} (tabela {i}).wiki").exists():
                pedidos[f"Template:{mod}"] = pasta / f"{titulo} (tabela {i}).wiki"
    for x, txt in wikitextos(list(pedidos)).items():
        if txt:
            pedidos[x].write_text(txt, encoding="utf-8")
            print(f"wiki {x}: {len(txt)}", flush=True)


def redir() -> None:
    """Os redirecionamentos dos links dos clubes nas tabelas e nas matrizes dos artigos (identidade 1: um clube por
    artigo): {link: artigo final, ou None se o artigo não existe}, em wikipedia/redirecionamentos.json. Até 50 títulos
    por chamada (só prop=info, sem o texto)."""
    pasta = DADOS / "wikipedia"
    arq = pasta / "redirecionamentos.json"
    feito = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    alvos = set()
    for t in TEMPORADAS:
        f = pasta / f"{wiki_titulo(t)}.wiki"
        if f.exists():
            for a in re.findall(r"\|\s*name_[^=|\s]+\s*=\s*\[\[([^\]|]+)", f.read_text(encoding="utf-8")):
                alvos.add(a.strip())
    falta = sorted(a for a in alvos if a not in feito)
    for i in range(0, len(falta), 50):
        grupo = falta[i:i + 50]
        js = _api({"action": "query", "prop": "info", "titles": "|".join(grupo), "redirects": 1, "format": "json",
                   "formatversion": 2})["query"]
        norm = {x["from"]: x["to"] for x in js.get("normalized", [])}
        red = {x["from"]: x["to"] for x in js.get("redirects", [])}
        pags = {p["title"]: p for p in js["pages"]}
        for a in grupo:
            n = norm.get(a, a)
            fim = red.get(n, n)
            feito[a] = None if pags.get(fim, {}).get("missing") else fim
        arq.write_text(json.dumps(dict(sorted(feito.items())), ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"redir: {min(i + 50, len(falta))} de {len(falta)}", flush=True)
        time.sleep(4)


def ogol(faixa: str | None = None) -> None:
    """faixa "2003-2010": só as temporadas que começam nesses anos. Inclui 2026/27 (para saber quem caiu)."""
    from ogol import calendario
    cache = CACHE / "ogol-nir-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in OGOL_ID if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"nir1_{t.replace('/', '-')}.json"
        if arq.exists():
            continue
        js = calendario(OGOL_ID[t], ano_inicio(t), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t} (edição {OGOL_ID[t]}): {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def espn(desde: str | None = None) -> None:
    """Os dias de jogo pelo ogol (a ESPN só responde um dia por vez), mais o dia seguinte; de 2008/09 a 2025/26."""
    from datetime import date, timedelta
    from espn import dias
    pasta = DADOS / "espn"
    pasta.mkdir(parents=True, exist_ok=True)
    for t in [t for t in TEMPORADAS if t >= (desde or ESPN_DESDE)]:
        arq = pasta / f"nir1_{t.replace('/', '-')}.json"
        og = DADOS / "ogol" / f"nir1_{t.replace('/', '-')}.json"
        if arq.exists() or not og.exists():
            continue
        lista = set()
        js_og = json.loads(og.read_text(encoding="utf-8"))
        for j in js_og:
            if j["data"] and not j["data"].startswith("0000"):
                d = date.fromisoformat(j["data"])
                lista |= {d, d + timedelta(days=1)}
        if any((j["data"] or "").startswith("0000") for j in js_og):
            # (2008/09 a 2010/11: o ogol dá os jogos do split sem data, "0000-00-00": todos os dias de março a junho)
            d = date(int(t[:4]) + 1, 3, 1)
            while d <= date(int(t[:4]) + 1, 6, 15):
                lista.add(d)
                d += timedelta(days=1)
        js = dias("nir.1", sorted(lista), CACHE / "espn-europa")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"espn {t}: {len(js)} jogos, {sum(1 for j in js if j['lances'])} com lances", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
