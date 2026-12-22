"""Baixa as fontes do campeonato sérvio (srb-1), 1992/93 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/srb-1/):
  ogol   ogol (zerozero, "liga-jugoslava" até 2001/02, vazias; "liga-servia-e-montenegro" de 2002/03 a 2005/06;
         "liga-servia" desde 2006/07): calendário de cada edição. Páginas em data/cache/ogol-srb-1/. Inclui 2026/27
         (para saber quem caiu em 2025/26).
  rsssf  RSSSF: campeões (tablesj/joegchamp.html), artilheiros (joegtops.html) e a página de cada temporada
         (tablesj/joeg93.html ... joeg06.html, tabless/serv07.html ... serv09.html, serv2010.html ...).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1992–93 First League of FR Yugoslavia", "2003–04 First League
         of Serbia and Montenegro", "2006–07 Serbian SuperLiga"), com os modelos de tabela, e o artigo da liga
         ("Serbian SuperLiga", com os campeões).
A ESPN ("srb.1" não responde) e o football-data não têm a liga sérvia.

Uso: python coleta/srb-1/baixar.py ogol rsssf wiki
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

from edicoes import CACHE, DADOS, TEMPORADAS, ogol_competicao, ogol_rotulo, rsssf_url, wiki_titulo  # noqa: E402


def rsssf() -> None:
    d = pegar("https://www.rsssf.org/tablesj/joegchamp.html", DADOS / "rsssf" / "joegchamp.html", espera=2.0)
    print(f"rsssf joegchamp: {len(d or b'')} bytes", flush=True)
    d = pegar("https://www.rsssf.org/tablesj/joegtops.html", DADOS / "rsssf" / "joegtops.html", espera=2.0)
    print(f"rsssf joegtops: {len(d or b'')} bytes", flush=True)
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
    lista = pasta / "Serbian SuperLiga.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Serbian SuperLiga", espera=2.0), encoding="utf-8")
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
    cache = CACHE / "ogol-srb-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = {}
    for comp in ("liga-jugoslava", "liga-servia-e-montenegro", "liga-servia"):
        eds[comp] = dict((n, i) for i, n in edicoes(comp, cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"srb1_{t.replace('/', '-')}.json"
        r = ogol_rotulo(t)
        ed_comp = eds[ogol_competicao(t)]
        if arq.exists() or r not in ed_comp:
            if r not in ed_comp:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(ed_comp[r], int(r[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
