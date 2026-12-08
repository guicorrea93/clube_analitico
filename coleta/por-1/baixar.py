"""Baixa as fontes da 1ª divisão portuguesa (por-1), 1934/35 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/por-1/):
  ogol   ogol (zerozero): calendário de cada edição, base dos jogos (rodada oficial, placar e código de cada clube).
         Páginas em data/cache/ogol-por-1/.
  esd    engsoccerdata (GitHub jalapic/engsoccerdata, GPL >= 2): 1ª divisão de 1994/95 em diante, só para conferência.
         Bruto em data/cache/engsoccerdata-europa/.
  fd     football-data.co.uk, P1.csv de 1994/95 a 2025/26: placar, hora, árbitro, estatísticas e cartões por time.
  rsssf  RSSSF: tabela final e matriz de resultados (porthist*.html, 1934/35 a 2004/05), página de cada temporada depois,
         lista de campeões (portchamp.html) e de artilheiros (porttops.html).
  wiki   Wikipédia em inglês: artigo de cada temporada (tabela final, punições), lista de campeões.
  espn   ESPN (liga por.1): hora, estádio, público, gols e cartões com minuto, nas temporadas que ela cobre.
  fichas ogol: ficha dos jogos sem autor (lista do importador, fichas_pendentes.json).
  tm     transfermarkt: ficha dos jogos que seguem sem autor (lista do importador, tm_pendentes.json; PT-019).

Uso: python coleta/por-1/baixar.py ogol esd fd rsssf wiki espn (depois do importador: fichas tm)
"""
from __future__ import annotations

import csv
import json
import re
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import CACHE, DADOS, TEMPORADAS, rsssf_url, temporada, wiki_titulo  # noqa: E402

FD = range(1994, 2026)


def esd() -> None:
    bruto = CACHE / "engsoccerdata-europa"
    pegar("https://raw.githubusercontent.com/jalapic/engsoccerdata/master/data-raw/portugal.csv", bruto / "portugal.csv")
    pasta = DADOS / "engsoccerdata"
    pasta.mkdir(parents=True, exist_ok=True)
    with (bruto / "portugal.csv").open(encoding="utf-8") as f, (pasta / "portugal_tier1.csv").open("w", encoding="utf-8", newline="") as g:
        r = csv.DictReader(f)
        w = csv.DictWriter(g, fieldnames=r.fieldnames)
        w.writeheader()
        n = 0
        for x in r:
            if x["tier"] == "1":
                w.writerow(x); n += 1
    print(f"engsoccerdata: {n} jogos da 1ª divisão")


def fd() -> None:
    for a in FD:
        cod = f"{str(a)[-2:]}{str(a + 1)[-2:]}"
        d = pegar(f"https://www.football-data.co.uk/mmz4281/{cod}/P1.csv", DADOS / "football-data" / f"P1_{cod}.csv", espera=1.5)
        print(f"football-data {cod}: {len((d or b'').splitlines()) - 1} linhas", flush=True)


def rsssf() -> None:
    urls = [rsssf_url(a) for a in TEMPORADAS] + ["https://www.rsssf.org/tablesp/portchamp.html",
                                                 "https://www.rsssf.org/tablesp/porttops.html"]
    for url in dict.fromkeys(urls):
        nome = url.rsplit("/", 1)[1]
        d = pegar(url, DADOS / "rsssf" / nome, espera=2.0)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = [wiki_titulo(a) for a in TEMPORADAS] + ["List of Portuguese football champions", "List of Primeira Liga top scorers"]
    for t in titulos:
        arq = pasta / (t.replace("/", "_") + ".wiki")
        if arq.exists():
            continue
        txt = wikitexto("en", t, espera=1.5)
        if txt is None:
            print(f"wiki: não achei '{t}'", flush=True)
            continue
        arq.write_text(txt, encoding="utf-8")
        print(f"wiki {t}: {len(txt)}", flush=True)
    # temporadas recentes: a tabela pode ficar num modelo à parte ("{{2024–25 Primeira Liga table}}")
    for a in TEMPORADAS:
        t = wiki_titulo(a)
        arq = pasta / f"{t} (tabela).wiki"
        if arq.exists() or not (pasta / f"{t}.wiki").exists():
            continue
        m = re.search(r"\{\{(\d{4}[–-]\d{2,4} Primeira (?:Liga|Divisão) table)\}\}", (pasta / f"{t}.wiki").read_text(encoding="utf-8"))
        if not m:
            continue
        txt = wikitexto("en", f"Template:{m.group(1)}", espera=1.5)
        if txt:
            arq.write_text(txt, encoding="utf-8")
            print(f"wiki Template:{m.group(1)}: {len(txt)}", flush=True)


def ogol(faixa: str | None = None) -> None:
    """faixa "1934-1960": só essas temporadas (para rodar várias frentes em paralelo)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-por-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = {int(n[:4]): i for i, n in edicoes("campeonato-portugues", cache)}
    (pasta / "edicoes.json").write_text(json.dumps({temporada(a): eds[a] for a in sorted(eds)}, indent=0), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    # 2026/27 (em andamento): só para saber quem caiu em 2025/26 (clubes da temporada seguinte)
    for a in sorted((a for a in TEMPORADAS + [TEMPORADAS[-1] + 1] if int(ini) <= a <= int(fim)), reverse=True):
        arq = pasta / f"por1_{a}.json"
        if arq.exists():
            continue
        js = calendario(eds[a], a, cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {temporada(a)}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def espn() -> None:
    """Dias de jogo pelos calendários do ogol (a ESPN só responde um dia por vez), mais o dia seguinte."""
    from datetime import timedelta
    from espn import dias
    pasta = DADOS / "espn"
    pasta.mkdir(parents=True, exist_ok=True)
    for a in range(2001, 2026):
        arq = pasta / f"por1_{a}.json"
        if arq.exists():
            continue
        lista = set()
        for o in json.loads((DADOS / "ogol" / f"por1_{a}.json").read_text(encoding="utf-8")):
            d = date.fromisoformat(o["data"])
            lista |= {d, d + timedelta(days=1)}
        js = dias("por.1", sorted(lista), CACHE / "espn-europa")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"espn {temporada(a)}: {len(js)} jogos, {sum(1 for j in js if j['lances'])} com lances", flush=True)


def rsssf_gols() -> None:
    """Páginas da RSSSF de 1999/00 a 2005/06 (tablesp/port00.html ... port06.html), com os autores dos gols (revisão PT-019)."""
    for f in range(2000, 2007):
        nome = f"port{str(f)[-2:]}.html"
        d = pegar(f"https://www.rsssf.org/tablesp/{nome}", DADOS / "rsssf" / nome, espera=2.0)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)


def fichas() -> None:
    """Ficha do ogol dos jogos com gols e sem autor (a ESPN e a RSSSF faltam ou não fecham), listados pelo importador em
    data/coleta/por-1/fichas_pendentes.json. Em data/cache/ogol-por-1/fichas/."""
    arq = DADOS / "fichas_pendentes.json"
    if not arq.exists():
        return
    for oid in json.loads(arq.read_text(encoding="utf-8")):
        d = pegar(f"https://www.ogol.com.br/jogo.php?id={oid}", CACHE / "ogol-por-1" / "fichas" / f"{oid}.html", espera=2.0)
        print(f"ficha ogol {oid}: {len(d or b'')} bytes", flush=True)


def tm() -> None:
    """Ficha do transfermarkt dos jogos que seguem sem autor (PT-019), listados pelo importador em
    data/coleta/por-1/tm_pendentes.json. Calendário e fichas em data/cache/tm-por-1/."""
    import transfermarkt
    arq = DADOS / "tm_pendentes.json"
    if arq.exists():
        transfermarkt.baixar(json.loads(arq.read_text(encoding="utf-8")), CACHE / "tm-por-1", "PO1", pegar)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:   # "ogol=1934-1960" passa a faixa de temporadas
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
