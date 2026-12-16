"""Baixa as fontes do campeonato romeno (rou-1), 1909/10 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/rou-1/):
  ogol   ogol (zerozero, "liga-romena"): calendário de cada edição desde 1946/47. Páginas em data/cache/ogol-rou-1/.
         Inclui 2026/27 (para saber quem caiu em 2025/26). De 1954 a 1956, a edição do ogol com o ano seguinte
         (ogol_rotulo).
  fd     football-data.co.uk, ROU.csv ("new"), desde 2012/13: placar e hora.
  rsssf  RSSSF (tablesr): campeões (roemchamp.html), artilheiros (roemtops.html), as tabelas e o mata-mata de 1909/10 a
         1997/98 (roemhist.html) e a página de cada temporada desde 1998/99 (roem99.html ... roem09.html, roem2010.html ...).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1932–33 Divizia A", "2006–07 Liga I"), com os modelos de tabela.
A ESPN não tem a liga romena (a liga "rou.1" responde sem jogos): sem autores dos gols e cartões por ela.

Uso: python coleta/rou-1/baixar.py ogol fd rsssf wiki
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

from edicoes import CACHE, DADOS, OGOL_DESDE, TEMPORADAS, ogol_rotulo, rsssf_url, wiki_titulo  # noqa: E402


def fd() -> None:
    d = pegar("https://www.football-data.co.uk/new/ROU.csv", DADOS / "football-data" / "ROU.csv", espera=1.5)
    print(f"football-data ROU: {len((d or b'').splitlines()) - 1} linhas", flush=True)


def rsssf() -> None:
    for n in ("roemchamp", "roemtops", "roemhist"):
        d = pegar(f"https://www.rsssf.org/tablesr/{n}.html", DADOS / "rsssf" / f"{n}.html", espera=2.0)
        print(f"rsssf {n}: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        if url.endswith("roemhist.html"):
            continue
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
    """faixa "1946-1990": só as temporadas que começam nesses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-rou-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes("liga-romena", cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    alvo = [t for t in TEMPORADAS if t >= OGOL_DESDE or "/" not in t] + ["2026/27"]
    for t in sorted((t for t in alvo if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"rou1_{t.replace('/', '-')}.json"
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
