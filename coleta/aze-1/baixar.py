"""Baixa as fontes do campeonato azerbaijano (aze-1), 1992 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/aze-1/):
  ogol   ogol (zerozero, "premyer-liqasi"): calendário de cada edição. Páginas em data/cache/ogol-aze-1/. Inclui 2026/27
         (para saber quem caiu em 2025/26). 1992 e 1993 são as edições "1991/92" e "1992/93" do ogol (ogol_rotulo).
  rsssf  RSSSF (tablesa): campeões (azerchamp.html) e a página de cada temporada (azer92.html ... azer09.html,
         azer2010.html ...; 2003/04 é azer03a.html).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1992 Azerbaijan Top League", "2007–08 Azerbaijan Premier
         League"), com os modelos de tabela, e o artigo da liga ("Azerbaijan Premier League", com os campeões e os
         artilheiros).
A ESPN ("aze.1" responde 400) e o football-data não têm a liga azerbaijana: sem autores dos gols e cartões por eles.

Uso: python coleta/aze-1/baixar.py ogol rsssf wiki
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

from edicoes import CACHE, DADOS, TEMPORADAS, ogol_rotulo, rsssf_nome, rsssf_url, wiki_titulo  # noqa: E402


def rsssf() -> None:
    d = pegar("https://www.rsssf.org/tablesa/azerchamp.html", DADOS / "rsssf" / "azerchamp.html", espera=2.0)
    print(f"rsssf azerchamp: {len(d or b'')} bytes", flush=True)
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
    lista = pasta / "Azerbaijan Premier League.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Azerbaijan Premier League", espera=2.0), encoding="utf-8")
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
    cache = CACHE / "ogol-aze-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes("premyer-liqasi", cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"aze1_{t.replace('/', '-')}.json"
        r = ogol_rotulo(t)
        if arq.exists() or r not in eds:
            if r not in eds:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(eds[r], int(r[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
