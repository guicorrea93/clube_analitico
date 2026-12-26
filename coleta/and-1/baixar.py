"""Baixa as fontes do campeonato andorrano (and-1), 1994/95 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/and-1/):
  ogol   ogol (zerozero, "liga-andorra"): calendário de cada edição desde 2008/09 (as de 1995/96 a 2007/08 vêm vazias),
         pelo id da edição (OGOL_ID em edicoes.py). Páginas em data/cache/ogol-and-1/. Inclui 2026/27 (para saber quem
         caiu em 2025/26).
  rsssf  RSSSF: campeões (tablesa/andochamp.html), as tabelas de 1995/96 a 1998/99 (andohist.html) e a página de cada
         temporada (tablesa/ando96.html ... ando09.html, ando2010.html ... ando2026.html; 1994/95 não tem página).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1995–96 Primera Divisió" ... "2025–26 Primera Divisió", com
         "1999–2000"), com os modelos de tabela, e o artigo da liga ("Primera Divisió"). 1994/95 não tem artigo.
  wiki_es  Wikipédia em espanhol: o artigo da liga ("Primera División de Andorra") e o de cada temporada, para os
         artilheiros (ajuste de 25/12/2026). Em data/coleta/and-1/wikipedia-es/.
  ogol_artilheiros  ogol: a lista de artilheiros de cada edição (estatísticas), em data/coleta/and-1/ogol/artilheiros/.
  tm_artilheiros    transfermarkt: a lista de artilheiros de cada temporada (AND1), em data/coleta/and-1/transfermarkt/.
A ESPN ("and.1" responde 400) e o football-data não têm a liga andorrana.

Uso: python coleta/and-1/baixar.py ogol rsssf wiki wiki_es ogol_artilheiros tm_artilheiros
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

from edicoes import CACHE, DADOS, OGOL_ID, TEMPORADAS, rsssf_nome, rsssf_url, wiki_titulo  # noqa: E402


def rsssf() -> None:
    for nome in ("andochamp", "andohist"):
        d = pegar(f"https://www.rsssf.org/tablesa/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.5)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS[1:]:   # (1994/95 não tem página)
        d = pegar(rsssf_url(t), DADOS / "rsssf" / f"{rsssf_nome(t)}.html", espera=2.5)
        print(f"rsssf {rsssf_nome(t)}: {len(d or b'')} bytes", flush=True)


def _modelos(pasta: Path, titulo: str) -> None:
    from wikipedia import wikitexto
    txt = (pasta / f"{titulo}.wiki").read_text(encoding="utf-8")
    padrao = r"\{\{(\d{4}(?:[–-]\d{2,4})? [A-Za-zÀ-ÿ' .-]+? (?:table|results))\}\}"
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
    lista = pasta / "Primera Divisió.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Primera Divisió", espera=3.0), encoding="utf-8")
    for t in TEMPORADAS[1:]:   # (1994/95 não tem artigo)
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


def es_titulo(t: str) -> str:
    """O artigo da temporada na Wikipédia em espanhol: "Primera División de Andorra 1996-97" ("1999-2000")."""
    return f"Primera División de Andorra {t[:4]}-{'2000' if t == '1999/00' else t[-2:]}"


def wiki_es() -> None:
    """Ajuste de 25/12/2026, artilheiros: o artigo da liga na Wikipédia em espanhol ("Primera División de Andorra", a
    coluna "Goleador" do "Historial") e o de cada temporada (o "Máximo goleador" da ficha e a tabela "Máximos
    goleadores"). Em data/coleta/and-1/wikipedia-es/."""
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia-es"
    pasta.mkdir(parents=True, exist_ok=True)
    for titulo in ["Primera División de Andorra"] + [es_titulo(t) for t in TEMPORADAS[1:]]:
        arq = pasta / f"{titulo}.wiki"
        if arq.exists():
            continue
        txt = wikitexto("es", titulo, espera=3.0)
        if txt is None:
            print(f"wiki es: não achei '{titulo}'", flush=True)
            continue
        arq.write_text(txt, encoding="utf-8")
        print(f"wiki es {titulo}: {len(txt)}", flush=True)


def ogol_artilheiros() -> None:
    """Ajuste de 25/12/2026: a lista de artilheiros de cada edição do ogol (a tabela "Artilheiro" das estatísticas), em
    data/coleta/and-1/ogol/artilheiros/ (artilheiros_fontes.py)."""
    from artilheiros_fontes import baixar_ogol
    baixar_ogol(pegar, {t: OGOL_ID[t] for t in TEMPORADAS if t in OGOL_ID}, DADOS / "ogol" / "artilheiros")


def tm_artilheiros() -> None:
    """Ajuste de 25/12/2026: a lista de artilheiros de cada temporada no transfermarkt (AND1), em
    data/coleta/and-1/transfermarkt/ (artilheiros_fontes.py)."""
    from artilheiros_fontes import baixar_tm
    baixar_tm(pegar, "AND1", {t: int(t[:4]) for t in TEMPORADAS[1:]}, DADOS / "transfermarkt")


def ogol() -> None:
    from ogol import calendario
    cache = CACHE / "ogol-and-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "edicoes.json").write_text(json.dumps(OGOL_ID, indent=0, ensure_ascii=False), encoding="utf-8")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if t in OGOL_ID), reverse=True):
        arq = pasta / f"and1_{t.replace('/', '-')}.json"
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
