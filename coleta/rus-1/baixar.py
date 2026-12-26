"""Baixa as fontes do campeonato russo (rus-1), 1992 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/rus-1/):
  ogol   ogol (zerozero, "liga-russa"): calendário de cada edição, desde 1992. Páginas em data/cache/ogol-rus-1/. Inclui
         2026/27 (para saber quem caiu em 2025/26).
  rsssf  RSSSF (tablesr): campeões (ruschamp.html), artilheiros (rustops.html) e a página de cada temporada (rus92.html ...
         rus09.html, rus2010.html, rus2012.html = 2011/12 ... rus2026.html), em UTF-16.
  wiki   Wikipédia em inglês: artigo de cada temporada ("1992 Russian Top League", "1998 Russian Top Division", "2002
         Russian Premier League", "2011–12 Russian Premier League"), com os modelos de tabela (desde 2014–15), e o artigo
         da liga ("Russian Premier League", com os campeões).
  espn   ESPN ("rus.1"): jogos com gols e cartões, desde 2007 (antes a ESPN não tem a liga russa).
  tm     transfermarkt (revisão de 26/12/2026, RUS1-004): o calendário (gesamtspielplan RU1) de 1992 a 2006, saison_id = ano
         - 1, em transfermarkt/cal/<saison_id>.html: a 3ª fonte das datas. 1991, 1994, 1997, 1998 e 2002 foram copiadas da
         revisão (data/cache/revisao/RUS1/tm_RU1_<ano>.html); as outras, baixadas em 26/12/2026.
  wiki_ru  Wikipédia russa (revisão de 26/12/2026, RUS1-001/002): a página de cada temporada ("Чемпионат России по футболу
         1993", "... 2011/2012") e, desde 2015/16, o modelo da tabela, em wikipedia_ru/<temporada>.txt e
         <temporada>_tabela.txt: a 3ª fonte da ordem oficial. Copiadas da revisão (data/cache/revisao/RUS1/wikiru_*.json);
         o que faltar é baixado.
O football-data (RUS.csv, desde 2012/13) só tem placar e hora: não entra.

Uso: python coleta/rus-1/baixar.py ogol rsssf wiki espn tm wiki_ru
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

from edicoes import CACHE, DADOS, OGOL_COMPETICAO, TEMPORADAS, ogol_rotulo, rsssf_url, wiki_titulo  # noqa: E402


def rsssf() -> None:
    for nome in ("ruschamp", "rustops"):
        d = pegar(f"https://www.rsssf.org/tablesr/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.0)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.0)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def _modelos(pasta: Path, titulo: str) -> None:
    from wikipedia import wikitexto
    txt = (pasta / f"{titulo}.wiki").read_text(encoding="utf-8")
    padrao = r"\{\{(\d{4}(?:[–-]\d{2,4})? [A-Za-z' .-]+? (?:table|results))\}\}"
    for i, mod in enumerate(dict.fromkeys(re.findall(padrao, txt)), 1):
        arq = pasta / f"{titulo} (tabela {i}).wiki"
        if arq.exists():
            continue
        x = wikitexto("en", f"Template:{mod}", espera=2.0)
        if x:
            arq.write_text(x, encoding="utf-8")
            print(f"wiki Template:{mod}: {len(x)}", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    lista = pasta / "Russian Premier League.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Russian Premier League", espera=2.0), encoding="utf-8")
    for t in TEMPORADAS:
        titulo = wiki_titulo(t)
        arq = pasta / f"{titulo}.wiki"
        if not arq.exists():
            txt = wikitexto("en", titulo, espera=2.0)
            if txt is None:
                print(f"wiki: não achei '{titulo}'", flush=True)
                continue
            arq.write_text(txt, encoding="utf-8")
            print(f"wiki {titulo}: {len(txt)}", flush=True)
        _modelos(pasta, titulo)


def ogol(faixa: str | None = None) -> None:
    """faixa "1992-2000": só as temporadas que começam nesses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-rus-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes(OGOL_COMPETICAO, cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"rus1_{t.replace('/', '-')}.json"
        r = ogol_rotulo(t)
        if arq.exists() or r not in eds:
            if r not in eds:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(eds[r], int(r[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def espn(desde: str | None = None) -> None:
    """Dias de jogo pelo ogol (a ESPN só responde um dia por vez), mais o dia seguinte; desde 2007 (antes a ESPN não
    tem a liga russa)."""
    from datetime import date, timedelta
    from espn import dias
    pasta = DADOS / "espn"
    pasta.mkdir(parents=True, exist_ok=True)
    for t in TEMPORADAS:
        if int(t[:4]) < int(desde or 2007):
            continue
        rot = t.replace("/", "-")
        arq = pasta / f"rus1_{rot}.json"
        og = DADOS / "ogol" / f"rus1_{rot}.json"
        if arq.exists() or not og.exists():
            continue
        lista = set()
        for j in json.loads(og.read_text(encoding="utf-8")):
            if j["data"]:
                d = date.fromisoformat(j["data"])
                lista |= {d, d + timedelta(days=1)}
        js = dias("rus.1", sorted(lista), CACHE / "espn-europa")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"espn {rot}: {len(js)} jogos, {sum(1 for j in js if j['lances'])} com lances", flush=True)


def tm() -> None:
    import transfermarkt
    for a in range(1991, 2006):
        d = pegar(transfermarkt.URL_CAL.format(comp="RU1", ano=a), DADOS / "transfermarkt" / "cal" / f"{a}.html", espera=3.0)
        print(f"transfermarkt {a}: {len(transfermarkt.calendario((d or b'').decode('utf-8', 'replace')))} jogos", flush=True)


def wiki_ru() -> None:
    import re as re_
    import wiki_ru as wr
    for t in TEMPORADAS:
        rot = t.replace("/", "-")
        w = wr.wikitexto_cache(wr.titulo_temporada("Чемпионат России по футболу ", t), DADOS / "wikipedia_ru" / f"{rot}.txt")
        m = re_.search(r"\{\{\s*(Таблица чемпионата России по футболу [^}|]*)[}|]", w or "")
        if m:
            wr.wikitexto_cache("Шаблон:" + m.group(1).strip(), DADOS / "wikipedia_ru" / f"{rot}_tabela.txt")
        print(f"wiki_ru {t}: {len(w or '')}", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
