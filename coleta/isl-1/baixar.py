"""Baixa as fontes do campeonato islandês (isl-1), 1912 a 2026.

Fontes (cada uma numa pasta de data/coleta/isl-1/):
  ogol   ogol (zerozero, "liga-islandesa"): calendário de cada edição (só 1955, 1956 e desde 1970 têm os jogos; as
         outras vêm vazias). Páginas em data/cache/ogol-isl-1/. Inclui 2027 quando existir (para saber quem caiu).
  rsssf  RSSSF (tablesi): campeões (ijschamp.html), tabelas finais de 1912 a 1998 (ijshist.html), artilheiros
         (ijstops.html) e a página de cada temporada desde 1955 (ijs55.html ... ijs09.html, ijs2010.html ...).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1912 Úrvalsdeild" até 2021, "2022 Besta deild karla" desde
         2022), com os modelos de tabela de 2014, 2015 e 2017, e o artigo da liga ("Besta deild karla").
A ESPN ("isl.1" e "ice.1" respondem 400) e o football-data não têm a liga islandesa.

Uso: python coleta/isl-1/baixar.py ogol rsssf wiki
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
    for n in ("ijschamp", "ijshist", "ijstops"):
        d = pegar(f"https://www.rsssf.org/tablesi/{n}.html", DADOS / "rsssf" / f"{n}.html", espera=2.0)
        print(f"rsssf {n}: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS:
        url = rsssf_url(t)
        if not url:
            continue
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.0)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def _modelos(pasta: Path, titulo: str) -> None:
    """Tabela num modelo à parte ("{{2014_Úrvalsdeild_table}}", 2014, 2015 e 2017)."""
    from wikipedia import wikitexto
    txt = (pasta / f"{titulo}.wiki").read_text(encoding="utf-8")
    padrao = r"\{\{\s*(\d{4}[ _](?:Úrvalsdeild|Besta deild karla)[ _](?:table|results))\s*\}\}"
    for i, mod in enumerate(dict.fromkeys(re.findall(padrao, txt)), 1):
        arq = pasta / f"{titulo} (tabela {i}).wiki"
        if arq.exists():
            continue
        x = wikitexto("en", f"Template:{mod.replace('_', ' ')}", espera=3.0)
        if x:
            arq.write_text(x, encoding="utf-8")
            print(f"wiki Template:{mod}: {len(x)}", flush=True)


def wiki(semente: str | None = None) -> None:
    """semente: o JSON da pesquisa de escopo ({título: [destino, wikitexto]}, consulta de 22/12/2026), para não pedir de
    novo à Wikipédia o que já veio."""
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    sem = json.loads(Path(semente).read_text(encoding="utf-8")) if semente else {}
    lista = pasta / "Besta deild karla.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Besta deild karla", espera=3.0), encoding="utf-8")
    for t in TEMPORADAS:
        titulo = wiki_titulo(t)
        arq = pasta / f"{titulo}.wiki"
        if not arq.exists():
            destino, txt = sem.get(titulo, (None, None))
            if destino and destino != titulo:   # 1913 e 1914: redirecionam para o artigo da liga (sem jogos)
                print(f"wiki: '{titulo}' redireciona para '{destino}' (fica sem artigo)", flush=True)
                continue
            if txt is None:
                txt = wikitexto("en", titulo, espera=3.0)
            if txt is None:
                print(f"wiki: não achei '{titulo}'", flush=True)
                continue
            if re.match(r"(?i)\s*#redirect", txt):
                print(f"wiki: '{titulo}' é um redirecionamento (fica sem artigo)", flush=True)
                continue
            arq.write_text(txt, encoding="utf-8")
            print(f"wiki {titulo}: {len(txt)}", flush=True)
        _modelos(pasta, titulo)


def ogol(faixa: str | None = None) -> None:
    """faixa "1970-1990": só as temporadas desses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-isl-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes(OGOL_COMPETICAO, cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2027"] if int(ini) <= int(t) <= int(fim)), reverse=True):
        arq = pasta / f"isl1_{t}.json"
        r = ogol_rotulo(t)
        if arq.exists() or r not in eds:
            if r not in eds:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(eds[r], int(r), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
