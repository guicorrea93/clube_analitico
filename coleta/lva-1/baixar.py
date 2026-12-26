"""Baixa as fontes do campeonato letão (lva-1), 1922 a 2026.

Fontes (cada uma numa pasta de data/coleta/lva-1/):
  ogol   ogol (zerozero, "liga-leta"): calendário de cada edição (35 edições, de 1992 a 2026; as de antes de 2005 vêm
         vazias). Páginas em data/cache/ogol-lva-1/. A página da competição às vezes vem trocada (a AF Braga): confere
         as 35 edições.
  rsssf  RSSSF: campeões (tablesl/letchamp.html), as tabelas finais de 1921 a 1996 (lethist.html) e a página de cada
         temporada (let91.html ... let09.html, let2010.html ... let2026.html).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1922 Latvian Football Championship", "1930 Latvian Higher
         League", "1937–38 Latvian Higher League", "1991 Latvian SSR Higher League"), com os modelos de tabela, e o
         artigo da liga ("Latvian Higher League", com os campeões).
  kazhe  kazhe.lv ("Latvijas futbola vēsture 1907-1940"): a página de cada ano, de 1921 a 1940, com a matriz da liga
         antes da guerra (ajustes de 25/12/2026).
A ESPN ("lva.1" e "lat.1" respondem 400) e o football-data não têm a liga letã.

Uso: python coleta/lva-1/baixar.py ogol rsssf wiki kazhe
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

from edicoes import CACHE, DADOS, TEMPORADAS, ogol_rotulo, rsssf_url, wiki_titulo  # noqa: E402


def rsssf() -> None:
    d = pegar("https://www.rsssf.org/tablesl/letchamp.html", DADOS / "rsssf" / "letchamp.html", espera=2.5)
    print(f"rsssf letchamp: {len(d or b'')} bytes", flush=True)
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
    lista = pasta / "Latvian Higher League.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Latvian Higher League", espera=3.0), encoding="utf-8")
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
    """faixa "2005-2010": só as temporadas desses anos. Só as edições de 1992 a 2026 (o ogol não tem antes)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-lva-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = {}
    for tentativa in range(4):   # (a página da competição pode vir trocada: a AF Braga)
        eds = dict((n, i) for i, n in edicoes("liga-leta", cache))
        if len(eds) >= 35 and all(str(a) in eds for a in range(1992, 2027)):
            break
        (cache / "competicao_liga-leta.html").unlink(missing_ok=True)
        print(f"ogol: seletor com {len(eds)} edições (página trocada?): de novo", flush=True)
    else:
        raise SystemExit("ogol: o seletor da liga-leta não trouxe as 35 edições")
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2027"] if "/" not in t and int(ini) <= int(t[:4]) <= int(fim)
                     and int(t) >= 1992), reverse=True):
        arq = pasta / f"lva1_{t}.json"
        r = ogol_rotulo(t)
        if arq.exists() or r not in eds:
            if r not in eds:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(eds[r], int(r[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def kazhe() -> None:
    """As páginas por ano do kazhe.lv ("Latvijas futbola vēsture 1907-1940"), de 1921 a 1940, com a matriz da liga antes
    da guerra (ajustes de 25/12/2026; lidas por kazhe.py). O endereço com "www" responde 404 e tem o certificado de outro
    nome: vale o https://kazhe.lv/."""
    pasta = DADOS / "kazhe"
    pasta.mkdir(parents=True, exist_ok=True)
    for a in range(1921, 1941):
        b = pegar(f"https://kazhe.lv/futbols/gadi/{a}", pasta / f"gadi_{a}.html", espera=3)
        print(f"kazhe {a}: {len(b or b'')} bytes", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
