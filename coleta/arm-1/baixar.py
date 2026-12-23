"""Baixa as fontes do campeonato armênio (arm-1), 1992 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/arm-1/):
  ogol   ogol (zerozero, "liga-armenia"): calendário de cada edição desde 2007 (as de 1993 a 2006 vêm vazias; 1992 não
         está no seletor). Páginas em data/cache/ogol-arm-1/. Inclui 2026/27 (para saber quem caiu em 2025/26).
  rsssf  RSSSF: campeões (tablesa/armechamp.html), artilheiros (armetops.html) e a página de cada temporada
         (tablesa/arme92.html ... arme09.html, arme95/arme96/arme97/arme97b para 1995 a 1997, arme2010.html ...).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1992 Armenian Premier League", "2012–13 Armenian Premier
         League"), com os modelos de tabela, e o artigo da liga ("Armenian Premier League", com os campeões).
A ESPN ("arm.1" não responde) e o football-data não têm a liga armênia.

Uso: python coleta/arm-1/baixar.py ogol rsssf wiki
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

from edicoes import CACHE, DADOS, OGOL_DESDE, TEMPORADAS, ogol_competicao, ogol_rotulo, rsssf_url, wiki_titulo  # noqa: E402


def rsssf() -> None:
    for nome in ("armechamp", "armetops"):
        d = pegar(f"https://www.rsssf.org/tablesa/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.5)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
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
    lista = pasta / "Armenian Premier League.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "Armenian Premier League", espera=3.0), encoding="utf-8")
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
    """faixa "2007-2012": só as temporadas que começam nesses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-arm-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    # a página da competição ("/competicao/liga-armenia") não traz o seletor de edições; a de uma edição traz: ela vai para
    # o arquivo da competição no cache, que edicoes() lê
    comp = cache / "competicao_liga-armenia.html"
    if not comp.exists() or b"<select" not in comp.read_bytes():
        comp.unlink(missing_ok=True)
        pegar("https://www.ogol.com.br/edicao/fastex-premier-league-2026-27/220404", comp, espera=3.0)
    eds = {"liga-armenia": dict((n, i) for i, n in edicoes("liga-armenia", cache))}
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if t >= OGOL_DESDE and int(ini) <= int(t[:4]) <= int(fim)),
                    reverse=True):
        arq = pasta / f"arm1_{t.replace('/', '-')}.json"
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
