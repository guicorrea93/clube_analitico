"""Baixa as fontes do campeonato sueco (swe-1), 1896 a 2026.

Fontes (cada uma numa pasta de data/coleta/swe-1/):
  ogol     ogol (zerozero, "liga-sueca"): calendário de cada edição desde 1939/40, pelo rótulo do ogol (o ano final:
           "1940" = 1939/40). Páginas em data/cache/ogol-swe-1/. Inclui 2027 quando existir (para saber quem caiu).
  fd       football-data.co.uk, SWE.csv ("new"), desde 2012: placar e hora.
  rsssf    RSSSF (tablesz): campeões (zwedchamp.html), artilheiros (zwedtops.html), tabelas finais de 1924/25 a 1997
           (zwedhist.html) e a página de cada temporada desde 1998 (zwed98.html ... zwed09.html, zwed2010.html ...).
  wiki     Wikipédia em inglês: artigo de cada temporada da Allsvenskan, com os modelos de tabela e matriz.
  wiki_sv  Wikipédia em sueco: a copa Svenska Mästerskapet de cada ano (1896 a 1925), com as rodadas e as datas.
  espn     ESPN (liga swe.1): hora, estádio, público, gols e cartões, desde 2008 (dias de jogo pelo ogol). JSON bruto por
           dia em data/cache/espn-europa/swe.1/.
  wiki_sv_liga  Wikipédia em sueco: páginas da Allsvenskan e dos clubes usadas nas correções da revisão (24/12/2026).
  tm       transfermarkt: calendário completo de cada temporada de 1998 a 2026 (datas; SWE1-008), em transfermarkt/.

Uso: python coleta/swe-1/baixar.py ogol fd rsssf wiki wiki_sv espn wiki_sv_liga tm=1998-2026
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import CACHE, COPA, DADOS, OGOL_DESDE, TEMPORADAS, ogol_rotulo, rsssf_urls, wiki_sv_titulo, wiki_titulo  # noqa: E402


def fd() -> None:
    d = pegar("https://www.football-data.co.uk/new/SWE.csv", DADOS / "football-data" / "SWE.csv", espera=1.5)
    print(f"football-data SWE: {len((d or b'').splitlines()) - 1} linhas", flush=True)


def rsssf() -> None:
    for n in ("zwedchamp", "zwedtops", "zwedhist"):
        d = pegar(f"https://www.rsssf.org/tablesz/{n}.html", DADOS / "rsssf" / f"{n}.html", espera=2.0)
        print(f"rsssf {n}: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS:
        for url in rsssf_urls(t):
            d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.0)
            if d:
                print(f"rsssf {t}: {url.rsplit('/', 1)[1]} {len(d)} bytes", flush=True)


def _modelos(pasta: Path, lingua: str, titulo: str, padrao: str) -> None:
    from wikipedia import wikitexto
    txt = (pasta / f"{titulo}.wiki").read_text(encoding="utf-8")
    for i, mod in enumerate(dict.fromkeys(re.findall(padrao, txt)), 1):
        arq = pasta / f"{titulo} (tabela {i}).wiki"
        if arq.exists():
            continue
        x = wikitexto(lingua, f"Template:{mod}" if lingua == "en" else f"Mall:{mod}", espera=2.0)
        if x:
            arq.write_text(x, encoding="utf-8")
            print(f"wiki {lingua} Template:{mod}: {len(x)}", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    for t in (t for t in TEMPORADAS if t not in COPA):
        titulo = wiki_titulo(t)
        arq = pasta / f"{titulo}.wiki"
        if not arq.exists():
            txt = wikitexto("en", titulo, espera=2.0)
            if txt is None:
                print(f"wiki: não achei '{titulo}'", flush=True)
                continue
            arq.write_text(txt, encoding="utf-8")
            print(f"wiki {titulo}: {len(txt)}", flush=True)
        _modelos(pasta, "en", titulo, r"\{\{(\d{4}(?:[–-]\d{2,4})? [A-Za-z' .-]+? (?:table|results))\}\}")


def wiki_sv() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia-sv"
    pasta.mkdir(parents=True, exist_ok=True)
    for t in COPA:
        titulo = wiki_sv_titulo(t)
        arq = pasta / f"{titulo}.wiki"
        if arq.exists():
            continue
        txt = wikitexto("sv", titulo, espera=2.0)
        if txt is None:
            print(f"wiki sv: não achei '{titulo}'", flush=True)
            continue
        arq.write_text(txt, encoding="utf-8")
        print(f"wiki sv {titulo}: {len(txt)}", flush=True)


# páginas da Allsvenskan na Wikipédia em sueco usadas nas correções da revisão (SWE1-002 a 007, 013, 014): o arquivo tem
# "-" no lugar da "/" e "_" no lugar do ":" do título ("Fotbollsallsvenskan 1943-1944.wiki", "Mall_Poängtabell ...")
WIKI_SV_LIGA = ["Fotbollsallsvenskan 1933/1934", "Fotbollsallsvenskan 1943/1944", "Fotbollsallsvenskan 1953/1954",
                "Fotbollsallsvenskan 1982", "Fotbollsallsvenskan 1983", "Fotbollsallsvenskan 1984", "Fotbollsallsvenskan 1985",
                "Fotbollsallsvenskan 1986", "Fotbollsallsvenskan 1987", "Fotbollsallsvenskan 1988", "Fotbollsallsvenskan 1989",
                "Fotbollsallsvenskan 1990", "Fotbollsallsvenskan 1991", "Fotbollsallsvenskan 1992", "Fotbollsallsvenskan 2004",
                "Fotbollsallsvenskan 2026", "Svenska mästare i fotboll", "Kalmar FF", "IF Swithiod",
                # clubes da copa sem cidade no cadastro (SWE1-016) e os de identidade em dúvida (SWE1-009, SWE1-012)
                "IF Ellnar", "IF Nord", "IF Norden", "IF Vikingen", "IK Amatören", "IS Göta", "Jannelunds SK", "Rantens IF",
                "Vikingarnas FK", "IF Svithiod", "IF Sleipner",
                # as tabelas das páginas (modelos à parte): SWE1-007 e SWE1-014
                "Mall:Poängtabell för Fotbollsallsvenskan 1943/1944", "Mall:Poängtabell för Fotbollsallsvenskan 1953/1954",
                "Mall:Poängtabell för Fotbollsallsvenskan 1933/1934"]


def wiki_sv_liga() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia-sv"
    pasta.mkdir(parents=True, exist_ok=True)
    for titulo in WIKI_SV_LIGA:
        arq = pasta / f"{titulo.replace('/', '-').replace(':', '_')}.wiki"
        if arq.exists():
            continue
        txt = wikitexto("sv", titulo, espera=3.0)
        if txt is None:
            print(f"wiki sv: não achei '{titulo}'", flush=True)
            continue
        arq.write_text(txt, encoding="utf-8")
        print(f"wiki sv {titulo}: {len(txt)}", flush=True)


def tm(faixa: str = "1998-2026") -> None:
    """transfermarkt: calendário completo da Allsvenskan (gesamtspielplan SE1), para as datas que o ogol erra (SWE1-008).
    O saison_id é o ano anterior (saison_id=1999 = 2000). A página fica em data/cache/transfermarkt-swe-1/ e os jogos
    (data, clubes, placar e o código da ficha), em transfermarkt/SE1_<ano>.json."""
    from tm_swe import calendario
    ini, _, fim = faixa.partition("-")
    pasta = DADOS / "transfermarkt"
    pasta.mkdir(parents=True, exist_ok=True)
    for a in range(int(ini), int(fim or ini) + 1):
        d = pegar(f"https://www.transfermarkt.com/allsvenskan/gesamtspielplan/wettbewerb/SE1/saison_id/{a - 1}",
                  CACHE / "transfermarkt-swe-1" / f"SE1_{a}.html", espera=3.0)
        js = calendario((d or b"").decode("utf-8", "replace"))
        (pasta / f"SE1_{a}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"transfermarkt {a}: {len(d or b'')} bytes, {len(js)} jogos", flush=True)


def ogol(faixa: str | None = None) -> None:
    """faixa "1940-1990": só as temporadas que terminam nesses anos (o rótulo do ogol)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-swe-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes("liga-sueca", cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    alvo = [t for t in TEMPORADAS if t not in COPA and ("/" not in t or t >= OGOL_DESDE)] + ["2027"]
    for t in sorted((t for t in alvo if int(ini) <= int(ogol_rotulo(t)) <= int(fim)), reverse=True):
        arq = pasta / f"swe1_{t.replace('/', '-')}.json"
        rot = ogol_rotulo(t)
        if arq.exists() or rot not in eds:
            if rot not in eds:
                print(f"ogol: sem a edição {rot}", flush=True)
            continue
        js = calendario(eds[rot], int(rot), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def espn() -> None:
    """Dias de jogo pelo ogol (a ESPN só responde um dia por vez), mais o dia seguinte; de 2008 a 2026."""
    from espn import dias
    pasta = DADOS / "espn"
    pasta.mkdir(parents=True, exist_ok=True)
    for a in range(2008, 2027):
        arq = pasta / f"swe1_{a}.json"
        og = DADOS / "ogol" / f"swe1_{a}.json"
        if arq.exists() or not og.exists():
            continue
        lista = set()
        for j in json.loads(og.read_text(encoding="utf-8")):
            if j["data"]:
                d = date.fromisoformat(j["data"])
                lista |= {d, d + timedelta(days=1)}
        js = dias("swe.1", sorted(lista), CACHE / "espn-europa")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"espn {a}: {len(js)} jogos, {sum(1 for j in js if j['lances'])} com lances", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
