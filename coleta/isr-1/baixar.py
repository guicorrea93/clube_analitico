"""Baixa as fontes do campeonato israelense (isr-1), 1949/50 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/isr-1/):
  ogol   ogol (zerozero, "liga-israelita"): calendário de cada edição (os jogos só desde por volta de 1990/91). Páginas em
         data/cache/ogol-isr-1/. Inclui 2026/27 (para saber quem caiu em 2025/26).
  rsssf  RSSSF (tablesi): campeões (israchamp.html), artilheiros (isratops.html), as temporadas até 1987/88 (israhist.html) e a página de cada
         temporada (isra86.html, isra89.html ... isra09.html, isra2010.html ...).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1955–56 Liga Leumit", "1999–2000 Israeli Premier League"), com
         os modelos de tabela, e a lista de campeões ("List of Israeli football champions").
  espn   ESPN ("isr.1"): jogos com gols e cartões, só nos anos recentes.
O football-data não tem a liga israelense.

Uso: python coleta/isr-1/baixar.py ogol rsssf wiki espn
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
    d = pegar("https://www.rsssf.org/tablesi/israchamp.html", DADOS / "rsssf" / "israchamp.html", espera=2.0)
    print(f"rsssf israchamp: {len(d or b'')} bytes", flush=True)
    d = pegar("https://www.rsssf.org/tablesi/isratops.html", DADOS / "rsssf" / "isratops.html", espera=2.0)
    print(f"rsssf isratops: {len(d or b'')} bytes", flush=True)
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
    lista = pasta / "List of Israeli football champions.wiki"
    if not lista.exists():
        lista.write_text(wikitexto("en", "List of Israeli football champions", espera=2.0), encoding="utf-8")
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
    cache = CACHE / "ogol-isr-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes("liga-israelita", cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if int(ini) <= int(t[:4]) <= int(fim)), reverse=True):
        arq = pasta / f"isr1_{t.replace('/', '-')}.json"
        r = ogol_rotulo(t)
        if arq.exists() or r not in eds:
            if r not in eds:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(eds[r], int(r[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def espn(desde: str | None = None) -> None:
    """Dias de jogo pelo ogol (a ESPN só responde um dia por vez), mais o dia seguinte; desde 2010/11 (antes a ESPN não
    tem a liga israelense)."""
    from datetime import date, timedelta
    from espn import dias
    pasta = DADOS / "espn"
    pasta.mkdir(parents=True, exist_ok=True)
    for a in range(int(desde or 2010), 2026):
        rot = f"{a}-{str(a + 1)[-2:]}"
        arq = pasta / f"isr1_{rot}.json"
        og = DADOS / "ogol" / f"isr1_{rot}.json"
        if arq.exists() or not og.exists():
            continue
        lista = set()
        for j in json.loads(og.read_text(encoding="utf-8")):
            if j["data"]:
                d = date.fromisoformat(j["data"])
                lista |= {d, d + timedelta(days=1)}
        js = dias("isr.1", sorted(lista), CACHE / "espn-europa")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"espn {rot}: {len(js)} jogos, {sum(1 for j in js if j['lances'])} com lances", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
