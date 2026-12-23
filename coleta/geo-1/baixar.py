"""Baixa as fontes do campeonato georgiano (geo-1), 1990 a 2026.

Fontes (cada uma numa pasta de data/coleta/geo-1/):
  ogol   ogol (zerozero, "liga-georgiana"): calendário de cada edição, pelo id (OGOL_ID em edicoes.py); as de 1991 a
         2004/05 vêm vazias e o ogol não tem 1990 nem 2016. Páginas em data/cache/ogol-geo-1/.
  rsssf  RSSSF (tablesg/): campeões (georchamp.html) e a página de cada temporada (geor90.html ... geor09.html,
         geor2010.html ... geor2016.html, geor2016a.html, geor2017.html ... geor2026.html), umas em UTF-16 e outras em
         cp1252.
  wiki   Wikipédia em inglês: artigo de cada temporada ("1990 Umaglesi Liga", "1999–2000 Umaglesi Liga", "2016 Umaglesi
         Liga", "2017 Erovnuli Liga" ...), com os modelos de tabela, e o artigo da liga ("Erovnuli Liga").
A ESPN ("geo.1" responde 400) e o football-data não têm a liga georgiana.

Uso: python coleta/geo-1/baixar.py ogol rsssf wiki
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

from edicoes import CACHE, DADOS, OGOL_ID, TEMPORADAS, rsssf_url, wiki_titulo  # noqa: E402


def rsssf() -> None:
    d = pegar("https://www.rsssf.org/tablesg/georchamp.html", DADOS / "rsssf" / "georchamp.html", espera=2.5)
    print(f"rsssf georchamp: {len(d or b'')} bytes", flush=True)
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
    lista = pasta / "Erovnuli Liga.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Erovnuli Liga", espera=3.0), encoding="utf-8")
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


def ogol() -> None:
    from ogol import calendario
    cache = CACHE / "ogol-geo-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "edicoes.json").write_text(json.dumps(OGOL_ID, indent=0, ensure_ascii=False), encoding="utf-8")
    for t in sorted((t for t in TEMPORADAS if t in OGOL_ID), reverse=True):
        arq = pasta / f"geo1_{t.replace('/', '-')}.json"
        if arq.exists():
            continue
        js = calendario(OGOL_ID[t], int(t[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
