"""Baixa as fontes do campeonato irlandês (irl-1), 1921/22 a 2026.

Fontes (cada uma numa pasta de data/coleta/irl-1/):
  ogol   ogol (zerozero, "liga-rep-irlanda-116"): calendário de cada edição (os jogos só desde 1996/97). Páginas em
         data/cache/ogol-irl-1/. As edições pelo id (OGOL_ID em edicoes.py: o ogol repete o rótulo "2003").
  rsssf  RSSSF (tablesi): campeões (ierchamp.html), artilheiros (iertops.html), as tabelas finais de 1921/22 a 2006
         (ierhist.html) e a página de cada temporada que existe (ier49.html, ier67.html, ier94.html ... ier09.html,
         ier2010.html ...; 404 nas outras).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1921–22 League of Ireland", "1985–86 League of Ireland Premier
         Division", "2003 League of Ireland Premier Division"), com os modelos de tabela, e o artigo da liga.
  espn   ESPN ("irl.1"): jogos com gols e cartões, de 2010 a 2025 (a API só responde um dia por vez).
  fd     football-data (/new/IRL.csv): placar e hora de 2012 a 2026.
  wikide Wikipédia em alemão: os artigos de 1944/45, 1945/46, 1948/49, 1949/50 e 1950/51 ("League of Ireland
         1950/51"), com a matriz de resultados ("Kreuztabelle"): a de 1950/51 falta no artigo em inglês (a dele é cópia da de
         1949/50; PE-23), e as outras corrigem placares da matriz em inglês (CORRIGE_MATRIZ); em
         data/coleta/irl-1/wikipedia-de/.
  footdk foot.dk: a tabela final de 1950/51 (Irstilling.asp?SeasonID=30, a fonte que o artigo em inglês cita), em
         data/coleta/irl-1/footdk/. O foot.dk não tem os jogos da Irlanda (só a tabela final, o artilheiro e as páginas
         dos clubes, também só com as tabelas); a tabela e o artilheiro são iguais aos da Wikipédia e da RSSSF
         (conferido em 25/12/2026).

Uso: python coleta/irl-1/baixar.py ogol rsssf wiki espn fd wikide footdk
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

from edicoes import (CACHE, DADOS, OGOL_COMPETICAO, OGOL_DESDE, OGOL_ID, TEMPORADAS, ogol_rotulo,  # noqa: E402
                     rsssf_url, wiki_titulo)


def rsssf() -> None:
    for nome in ("ierchamp", "iertops", "ierhist"):
        d = pegar(f"https://www.rsssf.org/tablesi/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.5)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        arq = DADOS / "rsssf" / url.rsplit("/", 1)[1]
        if arq.exists():
            continue
        d = pegar(url, arq, espera=2.5, tentativas=2)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def wikitextos(titulos: list[str], espera: float = 4.0, lingua: str = "en") -> dict[str, str | None]:
    """Wikitexto de vários artigos numa chamada só da API (até 20 por vez: menos pedidos, menos HTTP 429), seguindo os
    redirecionamentos: {título pedido: texto ou None}. `lingua`: a Wikipédia ("en"; "de" na wikide)."""
    import time
    import urllib.error
    import urllib.parse
    import urllib.request
    ua = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}
    res = {}
    for i in range(0, len(titulos), 20):
        grupo = titulos[i:i + 20]
        q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                                    "titles": "|".join(grupo), "redirects": 1, "format": "json", "formatversion": 2})
        for tentativa in range(10):   # 429: espera de 60 a 120 s e tenta de novo
            try:
                req = urllib.request.Request(f"https://{lingua}.wikipedia.org/w/api.php?{q}", headers=ua)
                with urllib.request.urlopen(req, timeout=60) as r:
                    js = json.loads(r.read())["query"]
                break
            except urllib.error.HTTPError as e:
                if e.code != 429 or tentativa == 9:
                    raise
                print(f"wiki: HTTP 429, espero {60 + 15 * tentativa} s", flush=True)
                time.sleep(60 + 15 * tentativa)
        volta = {}
        for chave in ("normalized", "redirects"):
            for x in js.get(chave, []):
                volta[x["to"]] = volta.get(x["from"], x["from"])
        for pag in js["pages"]:
            orig = volta.get(pag["title"], pag["title"])
            res[orig] = None if pag.get("missing") else pag["revisions"][0]["slots"]["main"]["content"]
        time.sleep(espera)
    return res


PADRAO_MODELO = r"\{\{(\d{4}(?:[–-]\d{2,4})? [A-Za-z' .-]+? (?:table|results))\}\}"


def wiki() -> None:
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = ["League of Ireland Premier Division", "List of League of Ireland champions"] + [wiki_titulo(t) for t in TEMPORADAS]
    falta = [x for x in titulos if not (pasta / f"{x}.wiki").exists()]
    for x, txt in wikitextos(falta).items():
        if txt is None:
            print(f"wiki: não achei '{x}'", flush=True)
            continue
        (pasta / f"{x}.wiki").write_text(txt, encoding="utf-8")
        print(f"wiki {x}: {len(txt)}", flush=True)
    # os modelos de tabela e de resultados chamados no artigo ("{{2026 League of Ireland Premier Division table}}")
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


def ogol(faixa: str | None = None) -> None:
    """faixa "1996-2000": só as temporadas que começam nesses anos. Inclui 2027 (se houver, para saber quem caiu)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-irl-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    lista = edicoes(OGOL_COMPETICAO, cache)
    (pasta / "edicoes.json").write_text(json.dumps(lista, indent=0, ensure_ascii=False), encoding="utf-8")
    eds = dict((n, i) for i, n in lista)
    ini, _, fim = (faixa or "0-9999").partition("-")
    desde = TEMPORADAS.index(OGOL_DESDE)
    for t in sorted((t for t in TEMPORADAS[desde:] + ["2027"] if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"irl1_{t.replace('/', '-')}.json"
        ed = OGOL_ID.get(t) or eds.get(ogol_rotulo(t))
        if arq.exists() or not ed:
            if not ed:
                print(f"ogol: sem a edição {t}", flush=True)
            continue
        js = calendario(ed, int(t[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t} (edição {ed}): {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def espn(desde: str | None = None) -> None:
    """Dias de jogo pelo ogol (a ESPN só responde um dia por vez), mais o dia seguinte; de 2010 a 2025 (amostras do
    escopo: 2004 e 2026 vazios)."""
    from datetime import date, timedelta
    from espn import dias
    pasta = DADOS / "espn"
    pasta.mkdir(parents=True, exist_ok=True)
    for a in range(int(desde or 2008), 2027):
        arq = pasta / f"irl1_{a}.json"
        og = DADOS / "ogol" / f"irl1_{a}.json"
        if arq.exists() or not og.exists():
            continue
        lista = set()
        for j in json.loads(og.read_text(encoding="utf-8")):
            if j["data"] and not j["data"].startswith("0000"):
                d = date.fromisoformat(j["data"])
                lista |= {d, d + timedelta(days=1)}
        js = dias("irl.1", sorted(lista), CACHE / "espn-europa")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"espn {a}: {len(js)} jogos, {sum(1 for j in js if j['lances'])} com lances", flush=True)


def wikide() -> None:
    """A matriz de 1950/51 na Wikipédia em alemão (PE-23: MATRIZ_DE no importar.py) e as de 1944/45, 1945/46, 1948/49 e
    1949/50 (os placares que corrigem a matriz do artigo em inglês: CORRIGE_MATRIZ)."""
    pasta = DADOS / "wikipedia-de"
    pasta.mkdir(parents=True, exist_ok=True)
    for titulo in (f"League of Ireland {t}" for t in ("1944/45", "1945/46", "1948/49", "1949/50", "1950/51")):
        arq = pasta / f"{titulo.replace('/', '-')}.wiki"
        if arq.exists():
            continue
        txt = wikitextos([titulo], lingua="de").get(titulo)
        if txt:
            arq.write_text(txt, encoding="utf-8")
        print(f"wiki (de) {titulo}: {len(txt or '')}", flush=True)


def footdk() -> None:
    d = pegar("https://foot.dk/Irstilling.asp?SeasonID=30", DADOS / "footdk" / "Irstilling_30.html", espera=3.0)
    print(f"foot.dk Irstilling 1950/51: {len(d or b'')} bytes", flush=True)


def fd() -> None:
    d = pegar("https://www.football-data.co.uk/new/IRL.csv", DADOS / "football-data" / "IRL.csv", espera=2.0)
    print(f"football-data IRL.csv: {len(d or b'')} bytes", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
