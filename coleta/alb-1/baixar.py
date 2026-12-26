"""Baixa as fontes do campeonato albanês (alb-1), 1930 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/alb-1/):
  ogol   ogol (zerozero, "liga-albanesa"): calendário de cada edição desde 1997/98 (as de antes vêm vazias), e a 2026/27
         (para saber quem caiu em 2025/26). Páginas em data/cache/ogol-alb-1/.
  rsssf  RSSSF (tablesa): campeões (albachamp.html) e a página de cada temporada (alba30.html ... alba99.html, alba00.html
         ... alba09.html, alba2010.html ...; alba49a.html é a de 1949).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1930 Albanian National Championship", "1962–63 Albanian National
         Championship", "2003–04 Kategoria Superiore"), os modelos de tabela que ele chamar e o artigo da liga.
  redir  os redirecionamentos dos links de clube das tabelas e das matrizes (para o cadastro, identidade 1):
         wikipedia/_redirecionamentos.json.
  transfermarkt  calendário da 2023/24 (gesamtspielplan, ALB1): a 2ª fonte de data dos jogos com a hora desconhecida
                 do ogol (25/12/2026).
A ESPN ("alb.1" responde 400) e o football-data não têm a liga albanesa.
Uso: python coleta/alb-1/baixar.py ogol rsssf wiki redir transfermarkt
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

from edicoes import (CACHE, DADOS, OGOL_COMPETICAO, OGOL_DESDE, PROXIMA, TEMPORADAS, ogol_rotulo,  # noqa: E402
                     rsssf_url, wiki_titulo)

UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}


def rsssf() -> None:
    d = pegar("https://www.rsssf.org/tablesa/albachamp.html", DADOS / "rsssf" / "albachamp.html", espera=2.5)
    print(f"rsssf albachamp: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        arq = DADOS / "rsssf" / url.rsplit("/", 1)[1]
        if arq.exists():
            continue
        d = pegar(url, arq, espera=2.5)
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


PADRAO_MODELO = r"\{\{\s*((?:\d{4}(?:[–-]\d{2,4})?) (?:Albanian|Kategoria)[A-Za-z' .-]*? (?:table|results))\s*\}\}"


def wiki() -> None:
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = ["Kategoria Superiore"] + [wiki_titulo(t) for t in TEMPORADAS]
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
        for alvo in re.findall(r"\|\s*name_[^=|\s]+\s*=\s*\[\[([^\]|#]+)", txt):
            links.add(alvo.strip())
        for alvo in re.findall(r"\|\s*team[12]\s*=\s*[^\n]*?\[\[([^\]|#]+)", txt):
            links.add(alvo.strip())
        for alvo in re.findall(r"\{\{\s*OneLegResult\s*\|[^}]*?\[\[([^\]|#]+)", txt):
            links.add(alvo.strip())
        for alvo in re.findall(r"\{\{\s*TwoLegResult\s*\|[^}]*?\[\[([^\]|#]+)", txt):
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
    """faixa "1997-2000": só as temporadas que começam nesses anos. Inclui a 2026/27 (para saber quem caiu)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-alb-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    lista = edicoes(OGOL_COMPETICAO, cache)
    (pasta / "edicoes.json").write_text(json.dumps(lista, indent=0, ensure_ascii=False), encoding="utf-8")
    eds = dict((n, i) for i, n in lista)
    ini, _, fim = (faixa or "0-9999").partition("-")
    desde = TEMPORADAS.index(OGOL_DESDE)
    for t in sorted((t for t in TEMPORADAS[desde:] + [PROXIMA] if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"alb1_{t.replace('/', '-')}.json"
        ed = eds.get(ogol_rotulo(t))
        if arq.exists() or not ed:
            if not ed:
                print(f"ogol: sem a edição {t}", flush=True)
            continue
        js = calendario(ed, int(t[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t} (edição {ed}): {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def transfermarkt() -> None:
    """transfermarkt (ALB1): o calendário da 2023/24 (gesamtspielplan), a 2ª fonte de data e hora para a data dos 4 jogos com a hora desconhecida do ogol (19:00 e 21:00 de Brasília)
    (25/12/2026). A página fica em data/coleta/alb-1/transfermarkt/; o importador lê a data e a hora (Europe/Berlin)."""
    url = f"https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/ALB1?saison_id=2023"
    d = pegar(url, DADOS / "transfermarkt" / "gesamtspielplan_2023.html", espera=3.0)
    print(f"transfermarkt 2023/24: {len(d or b'')} bytes", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
