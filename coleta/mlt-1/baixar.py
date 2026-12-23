"""Baixa as fontes do campeonato maltês (mlt-1), 1909/10 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/mlt-1/):
  ogol   ogol (zerozero, "liga-maltesa/513"): calendário de cada edição desde 2008/09 (as de antes vêm vazias), e a
         2026/27 (para saber quem caiu em 2025/26). Pelo id da edição (OGOL_ID em edicoes.py: a página da competição não
         tem o seletor). Páginas em data/cache/ogol-mlt-1/.
  rsssf  RSSSF (tablesm): campeões (maltchamp.html), as tabelas finais de 1909/10 a 1998/99 (malthist.html) e a página de
         cada temporada desde 1992/93 (malt93.html ... malt09.html, malt2010.html ... malt2026.html: o ano do FIM).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1909–10 Maltese Premier League", também na era da First
         Division), os modelos de tabela que ele chamar e o artigo da liga.
  redir  os redirecionamentos dos links de clube das tabelas e das matrizes (para o cadastro, identidade 1):
         wikipedia/_redirecionamentos.json.
A ESPN ("mlt.1", de 2016/17 a 2024/25) não tem os autores dos gols, e o football-data não tem Malta: ficam de fora.

Uso: python coleta/mlt-1/baixar.py ogol rsssf wiki redir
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
    for nome in ("maltchamp", "malthist"):
        d = pegar(f"https://www.rsssf.org/tablesm/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.5)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS:
        if int(t[:4]) < 1992:   # (não há página de temporada antes de 1992/93: malt90 a malt92 não existem)
            continue
        url = rsssf_url(t)
        arq = DADOS / "rsssf" / url.rsplit("/", 1)[1]
        if arq.exists():
            continue
        d = pegar(url, arq, espera=2.5, tentativas=3)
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


PADRAO_MODELO = r"\{\{\s*((?:\d{4}(?:[–-]\d{2,4})?) Maltese[A-Za-z' .-]*? (?:table|results))\s*\}\}"


def wiki() -> None:
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = ["Maltese Premier League", "List of Maltese football champions"] + [wiki_titulo(t) for t in TEMPORADAS]
    falta = [x for x in titulos if not (pasta / f"{x}.wiki").exists()]
    for x, txt in wikitextos(falta).items():
        if txt is None:
            print(f"wiki: não achei '{x}'", flush=True)
            continue
        (pasta / f"{x}.wiki").write_text(txt, encoding="utf-8")
        print(f"wiki {x}: {len(txt)}", flush=True)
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
        for alvo in re.findall(r"\{\{\s*(?:OneLegResult|TwoLegResult)\s*\|[^}]*?\[\[([^\]|#]+)", txt):
            links.add(alvo.strip())
        for alvo in re.findall(r"^\|[^\n]*?\[\[([^\]|#]+)", txt, flags=re.M):   # (as wikitables: 1933/34)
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
    """faixa "2008-2012": só as temporadas que começam nesses anos. Inclui a 2026/27 (para saber quem caiu)."""
    from ogol import PaginaTrocada, calendario
    cache = CACHE / "ogol-mlt-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in OGOL_ID if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"mlt1_{t.replace('/', '-')}.json"
        if arq.exists():
            continue
        try:
            js = calendario(OGOL_ID[t], int(t[:4]), cache)
        except PaginaTrocada as e:
            print(f"ogol {t}: {e}", flush=True)
            continue
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t} (edição {OGOL_ID[t]}): {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
