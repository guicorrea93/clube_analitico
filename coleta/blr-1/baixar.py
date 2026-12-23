"""Baixa as fontes do campeonato bielorrusso (blr-1), 1992 a 2026.

Fontes (cada uma numa pasta de data/coleta/blr-1/):
  ogol   ogol (zerozero, "liga-bielorrussa"): calendário de cada edição desde 1999 (as de 1992 a 1998 vêm vazias), pelo id
         da edição (OGOL_ID em edicoes.py: numa das vezes o ogol devolveu a página de outra competição no lugar da
         "liga-bielorrussa", com o seletor dela). Páginas em data/cache/ogol-blr-1/. O seletor não tem 2027.
  rsssf  RSSSF (tablesw/): campeões (witrchamp.html), artilheiros (witrtops.html) e a página de cada temporada
         (witr92.html, witr93.html = 1992/93, witr94.html = 1993/94, witr95.html = 1994/95, witr95b.html = o outono de
         1995, witr96.html ... witr09.html, witr2010.html ... witr2026.html), em ASCII, cp1252, UTF-8 com BOM ou UTF-16,
         e witr2027.html (só a copa de 2026/27).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1992 Belarusian Premier League", "1992–93 Belarusian Premier
         League" ... "2026 Belarusian Premier League"), com os modelos de tabela, e o artigo da liga ("Belarusian Premier
         League").
A ESPN ("blr.1" responde 400) e o football-data não têm a liga bielorrussa.

Uso: python coleta/blr-1/baixar.py ogol rsssf wiki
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
    d = pegar("https://www.rsssf.org/tablesw/witrchamp.html", DADOS / "rsssf" / "witrchamp.html", espera=2.5)
    print(f"rsssf witrchamp: {len(d or b'')} bytes", flush=True)
    d = pegar("https://www.rsssf.org/tablesw/witrtops.html", DADOS / "rsssf" / "witrtops.html", espera=2.5)
    print(f"rsssf witrtops: {len(d or b'')} bytes", flush=True)
    for url in list(dict.fromkeys(rsssf_url(t) for t in TEMPORADAS)) + ["https://www.rsssf.org/tablesw/witr2027.html"]:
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
    lista = pasta / "Belarusian Premier League.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Belarusian Premier League", espera=3.0), encoding="utf-8")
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
    """faixa "1999-2005": só as temporadas desses anos."""
    from ogol import calendario
    cache = CACHE / "ogol-blr-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "edicoes.json").write_text(json.dumps(OGOL_ID, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS if t in OGOL_ID and int(ini) <= int(t) <= int(fim)), reverse=True):
        arq = pasta / f"blr1_{t}.json"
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
