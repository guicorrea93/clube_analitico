"""Baixa as fontes do campeonato moldavo (mda-1), 1992 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/mda-1/):
  ogol   ogol (zerozero, "liga-moldava"): calendário de cada edição desde 2007/08 (as de 1992 a 2006/07 vêm vazias),
         pelo id da edição (OGOL_ID em edicoes.py). Páginas em data/cache/ogol-mda-1/. Inclui 2026/27 (para saber quem
         caiu em 2025/26).
  rsssf  RSSSF: campeões (tablesm/moldchamp.html) e a página de cada temporada (tablesm/mold92.html ... mold09.html,
         mold2010.html ... mold2017.html, mold2017a.html, mold2018.html, mold2019.html, mold2020.html, mold2022.html ...
         mold2027.html).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1992 Moldovan National Division", "2022–23 Moldovan Super Liga",
         "2025–26 Moldovan Liga"), com os modelos de tabela, e o artigo da liga ("Moldovan Liga").
A ESPN ("mda.1" não responde) e o football-data não têm a liga moldava.

Uso: python coleta/mda-1/baixar.py ogol rsssf wiki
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
    d = pegar("https://www.rsssf.org/tablesm/moldchamp.html", DADOS / "rsssf" / "moldchamp.html", espera=2.5)
    print(f"rsssf moldchamp: {len(d or b'')} bytes", flush=True)
    for url in list(dict.fromkeys(rsssf_url(t) for t in TEMPORADAS)) + ["https://www.rsssf.org/tablesm/mold2027.html"]:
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
    lista = pasta / "Moldovan Liga.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Moldovan Liga", espera=3.0), encoding="utf-8")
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
    cache = CACHE / "ogol-mda-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "edicoes.json").write_text(json.dumps(OGOL_ID, indent=0, ensure_ascii=False), encoding="utf-8")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if t in OGOL_ID), reverse=True):
        arq = pasta / f"mda1_{t.replace('/', '-')}.json"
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
