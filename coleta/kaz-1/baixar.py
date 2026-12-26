"""Baixa as fontes do campeonato cazaque (kaz-1), 1992 a 2026.

Fontes (cada uma numa pasta de data/coleta/kaz-1/):
  ogol   ogol (zerozero, "liga-cazaque"): calendário de cada edição desde 2007 (as de 1992 a 2006 vêm vazias). Páginas em
         data/cache/ogol-kaz-1/. Inclui 2027 (para saber quem caiu em 2026).
  rsssf  RSSSF (tablesk/): campeões (kazchamp.html) e a página de cada temporada (kaz92.html ... kaz09.html, kaz2010.html
         ... kaz2026.html), umas em UTF-16 e outras em cp1252.
  wiki   Wikipédia em inglês: artigo de cada temporada ("1992 Kazakhstan Premier League" ... "2026 Kazakhstan Premier
         League"), com os modelos de tabela (2017 e 2019), e o artigo da liga ("Kazakhstan Premier League").
  ru     Wikipédia em russo (3ª fonte da ex-URSS, parecer de 26/12/2026, item 8): a página de cada temporada
         ("Чемпионат Казахстана по футболу 1992" ... "2026": tabela, matriz e a seção "Изменения") e a da liga ("Призёры
         по годам", com o artilheiro de cada ano), em wikipedia_ru/<temporada>.txt e wikipedia_ru/campeonato.txt. Origem:
         as páginas que a revisão baixou em 25/12/2026 (data/cache/revisao/KAZ1/ruwiki_*.json, a API "parse"), e o que
         faltar pela API (wiki_ru.wikitexto_cache).
  tm     transfermarkt (KAS1, saison_id = ano - 1; KAZ1-017): o calendário de cada temporada (gesamtspielplan), com a data
         de cada jogo, em transfermarkt/kaz1_<temporada>.json ([{id, data, gm, gv, m, v, rodada}], o leitor comum
         transfermarkt.calendario mais a rodada do título "N.Matchday"). Origem: as páginas que a revisão baixou em
         25/12/2026 (data/cache/revisao/KAZ1/tm_gesamtspielplan_<ano>.html); o que faltar, em data/cache/transfermarkt-kaz-1/.
A ESPN ("kaz.1" responde 400) e o football-data não têm a liga cazaque.

Uso: python coleta/kaz-1/baixar.py ogol rsssf wiki ru tm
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

from edicoes import CACHE, DADOS, OGOL_COMPETICAO, OGOL_DESDE, TEMPORADAS, ogol_rotulo, rsssf_url, wiki_titulo  # noqa: E402


def rsssf() -> None:
    d = pegar("https://www.rsssf.org/tablesk/kazchamp.html", DADOS / "rsssf" / "kazchamp.html", espera=2.5)
    print(f"rsssf kazchamp: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.5)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def _modelos(pasta: Path, titulo: str) -> None:
    from wikipedia import wikitexto
    txt = (pasta / f"{titulo}.wiki").read_text(encoding="utf-8")
    padrao = r"\{\{(\d{4}(?:[–-]\d{2,4})? [A-Za-z' .-]+? (?:table|results))\}\}"
    for i, mod in enumerate(dict.fromkeys(re.findall(padrao, txt)), 1):
        arq = pasta / f"{titulo} (tabela {i}).wiki"
        if arq.exists():
            continue
        x = wikitexto("en", f"Template:{mod}", espera=3.0)
        if x:
            arq.write_text(x, encoding="utf-8")
            print(f"wiki Template:{mod}: {len(x)}", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    lista = pasta / "Kazakhstan Premier League.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Kazakhstan Premier League", espera=3.0), encoding="utf-8")
    for t in TEMPORADAS:
        titulo = wiki_titulo(t)
        arq = pasta / f"{titulo}.wiki"
        if not arq.exists():
            txt = wikitexto("en", titulo, espera=3.0)
            if txt is None:
                print(f"wiki: não achei '{titulo}'", flush=True)
                continue
            arq.write_text(txt, encoding="utf-8")
            print(f"wiki {titulo}: {len(txt)}", flush=True)
        _modelos(pasta, titulo)


def ogol(faixa: str | None = None) -> None:
    """faixa "2007-2012": só as temporadas desses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-kaz-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes(OGOL_COMPETICAO, cache))
    if not eds:
        raise SystemExit("ogol: a página da competição veio sem o seletor de edições (apague o cache e tente de novo)")
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2027"] if t >= OGOL_DESDE and int(ini) <= int(t) <= int(fim)), reverse=True):
        arq = pasta / f"kaz1_{t}.json"
        r = ogol_rotulo(t)
        if arq.exists() or r not in eds:
            if r not in eds:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(eds[r], int(r[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


RU_BASE = "Чемпионат Казахстана по футболу"


def ru() -> None:
    """Wikipédia ru: a página de cada temporada e a da liga (wikitexto), da cópia da revisão ou da API."""
    import wiki_ru
    rev = CACHE / "revisao" / "KAZ1"
    pasta = DADOS / "wikipedia_ru"
    pasta.mkdir(parents=True, exist_ok=True)
    for t, titulo, nome in [(t, wiki_ru.titulo_temporada(RU_BASE + " ", t), t) for t in TEMPORADAS] + \
            [("campeonato", RU_BASE, "campeonato")]:
        arq = pasta / f"{nome}.txt"
        cop = rev / f"ruwiki_{nome}.json"
        if not arq.exists() and cop.exists():
            w = json.loads(cop.read_text(encoding="utf-8")).get("parse", {}).get("wikitext") or ""
            arq.write_text(w, encoding="utf-8")
        w = wiki_ru.wikitexto_cache(titulo, arq)
        print(f"ru {nome}: {len(w or '')}", flush=True)


def tm() -> None:
    """transfermarkt: o calendário de cada temporada (KAS1, saison_id = ano - 1), em JSON."""
    import html as html_m
    import transfermarkt
    rev = CACHE / "revisao" / "KAZ1"
    pasta = DADOS / "transfermarkt"
    pasta.mkdir(parents=True, exist_ok=True)
    for t in TEMPORADAS:
        arq = pasta / f"kaz1_{t}.json"
        if arq.exists():
            continue
        cop = rev / f"tm_gesamtspielplan_{t}.html"
        if cop.exists():
            h = cop.read_text(encoding="utf-8", errors="replace")
        else:
            d = pegar(transfermarkt.URL_CAL.format(comp="KAS1", ano=int(t) - 1),
                      CACHE / "transfermarkt-kaz-1" / f"{int(t) - 1}.html", espera=3.0)
            h = (d or b"").decode("utf-8", "replace")
        cal = transfermarkt.calendario(h)
        rod = {}
        for bloco in re.split(r'<div class="content-box-headline">', h)[1:]:
            m = re.match(r"\s*(\d+)\.\s*Matchday", html_m.unescape(bloco))
            for i in re.findall(r'class="ergebnis-link" id="(\d+)"|/spielbericht/(\d+)"', bloco):
                rod.setdefault(i[0] or i[1], int(m.group(1)) if m else None)
        js = [dict(x, rodada=rod.get(x["id"])) for x in cal]
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"tm {t}: {len(js)} jogos, {sum(1 for x in js if x['data'])} com data, "
              f"{sum(1 for x in js if x['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
