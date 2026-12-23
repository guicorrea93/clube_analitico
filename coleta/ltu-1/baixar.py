"""Baixa as fontes do campeonato lituano (ltu-1), 1922 a 2026.

Fontes (cada uma numa pasta de data/coleta/ltu-1/):
  ogol   ogol (zerozero, "liga-lituana"): calendário de cada edição desde 2005 (o seletor tem 36 edições, de 1990 a 2026,
         sem 1994; as de antes de 2005 vêm vazias). Páginas em data/cache/ogol-ltu-1/. A página da competição às vezes
         vem trocada: confere as edições.
  rsssf  RSSSF: campeões (tablesl/litochamp.html), as tabelas finais de 1922 a 1998/99 (litohist.html), os artilheiros
         (litotops.html) e a página de cada temporada (lito90.html ... lito99.html, lito99b.html, lito00.html ...
         lito09.html, lito2010.html ... lito2026.html).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1922 LFF Lyga", "1937–38 LFF Lyga", "1990 Lithuanian Top
         League", "1991–92 A Lyga", "2026 Toplyga"), com as tabelas e as matrizes, e o artigo da liga ("Toplyga"); da
         Wikipédia em lituano, "1990 m. Lietuvos futbolo lyga" (o mata-mata de 1990, com as datas e os autores dos gols).
A ESPN ("ltu.1" e "lit.1" respondem 400) e o football-data não têm a liga lituana.

Uso: python coleta/ltu-1/baixar.py ogol rsssf wiki
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import CACHE, DADOS, OGOL_DESDE, TEMPORADAS, ogol_rotulo, rsssf_url, wiki_titulo  # noqa: E402

LT_1990 = "1990 m. Lietuvos futbolo lyga"


def rsssf() -> None:
    for nome in ("litochamp", "litohist", "litotops"):
        d = pegar(f"https://www.rsssf.org/tablesl/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.5)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.5)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    for lingua, titulo, arq in [("en", "Toplyga", pasta / "Toplyga.wiki"), ("lt", LT_1990, pasta / f"lt_{LT_1990}.wiki")] + \
            [("en", wiki_titulo(t), pasta / f"{wiki_titulo(t)}.wiki") for t in TEMPORADAS]:
        if arq.exists():
            continue
        txt = wikitexto(lingua, titulo, espera=3.0)
        if txt is None:
            print(f"wiki: não achei '{titulo}'", flush=True)
            continue
        arq.write_text(txt, encoding="utf-8")
        print(f"wiki {titulo}: {len(txt)}", flush=True)


def ogol(faixa: str | None = None) -> None:
    """faixa "2005-2010": só as temporadas desses anos. Só desde 2005 (as edições de antes vêm vazias)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-ltu-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = {}
    for tentativa in range(4):   # (a página da competição pode vir trocada)
        eds = dict((n, i) for i, n in edicoes("liga-lituana", cache))
        if len(eds) >= 36 and all(str(a) in eds for a in range(2005, 2027)):
            break
        (cache / "competicao_liga-lituana.html").unlink(missing_ok=True)
        print(f"ogol: seletor com {len(eds)} edições (página trocada?): de novo", flush=True)
    else:
        raise SystemExit("ogol: o seletor da liga-lituana não trouxe as 36 edições")
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS if "/" not in t and t >= OGOL_DESDE and int(ini) <= int(t) <= int(fim)),
                    reverse=True):
        arq = pasta / f"ltu1_{t}.json"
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
