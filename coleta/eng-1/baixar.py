"""Baixa as fontes da 1ª divisão inglesa (eng-1), 1888/89 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/eng-1/):
  esd    engsoccerdata (GitHub jalapic/engsoccerdata, GPL >= 2): todos os jogos da 1ª divisão, 1888-2024
         (faltam 2022/23 e 2025/26); punições de pontos (deductions.csv). Bruto em data/cache/engsoccerdata-europa/.
  fd     football-data.co.uk, E0.csv de 1993/94 a 2025/26: placar, hora, árbitro, estatísticas e cartões por time.
  rsssf  RSSSF (engpaul/FLA/<temporada>.html, Paul Felton e Barry Spencer): tabela final publicada, 1888/89-2006/07.
  wiki   Wikipédia em inglês: artigo de cada temporada (tabela final, punições, artilheiros) e lista de campeões.
  ogol   ogol: calendário de cada edição (rodada oficial e código de cada clube). Páginas em data/cache/ogol-eng-1/.
  espn   ESPN (liga eng.1), 2001/02 em diante: hora, estádio, público, gols e cartões com minuto.
  tm_horas  transfermarkt, calendário de 1992/93 a 2000/01: hora de cada jogo, para conferir a do ogol (PE-55).
            Páginas em data/cache/tm-eng-1/cal/.

Uso: python coleta/eng-1/baixar.py esd fd rsssf wiki ogol espn tm_horas
"""
from __future__ import annotations

import csv
import json
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import CACHE, DADOS, GUERRA, TEMPORADAS, temporada, wiki_titulo  # noqa: E402


def esd() -> None:
    bruto = CACHE / "engsoccerdata-europa"
    for f in ("england.csv", "deductions.csv", "teamnames.csv"):
        pegar(f"https://raw.githubusercontent.com/jalapic/engsoccerdata/master/data-raw/{f}", bruto / f)
    pasta = DADOS / "engsoccerdata"
    pasta.mkdir(parents=True, exist_ok=True)
    with (bruto / "england.csv").open(encoding="utf-8") as f, (pasta / "england_tier1.csv").open("w", encoding="utf-8", newline="") as g:
        r = csv.DictReader(f)
        w = csv.DictWriter(g, fieldnames=r.fieldnames)
        w.writeheader()
        n = 0
        for x in r:
            if x["tier"] == "1":
                w.writerow(x); n += 1
    with (bruto / "deductions.csv").open(encoding="utf-8") as f, (pasta / "deductions.csv").open("w", encoding="utf-8", newline="") as g:
        g.write(f.read())
    print(f"engsoccerdata: {n} jogos da 1ª divisão")


def fd() -> None:
    for a in range(1993, 2026):
        cod = f"{str(a)[-2:]}{str(a + 1)[-2:]}"
        d = pegar(f"https://www.football-data.co.uk/mmz4281/{cod}/E0.csv", DADOS / "football-data" / f"E0_{cod}.csv", espera=1.5)
        print(f"football-data {cod}: {len((d or b'').splitlines()) - 1} linhas", flush=True)


def rsssf() -> None:
    for a in range(1888, 2007):
        if a in GUERRA:
            continue
        t = f"{a}-{str(a + 1)[-2:]}"
        d = pegar(f"https://www.rsssf.org/engpaul/FLA/{t}.html", DADOS / "rsssf" / f"{t}.html", espera=2.0)
        print(f"rsssf {t}: {len(d or b'')} bytes", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = [wiki_titulo(a) for a in TEMPORADAS] + [
        "List of English football champions", "List of English football first tier top scorers"]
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


def ogol(faixa: str | None = None) -> None:
    """faixa "1888-1914": só essas temporadas (para rodar várias frentes em paralelo)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-eng-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = {int(n[:4]): i for i, n in edicoes("premier-league", cache)}
    (pasta / "edicoes.json").write_text(json.dumps({temporada(a): eds[a] for a in sorted(eds)}, indent=0), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for a in sorted((a for a in TEMPORADAS if int(ini) <= a <= int(fim)), reverse=True):
        arq = pasta / f"eng1_{a}.json"
        if arq.exists():
            continue
        js = calendario(eds[a], a, cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {temporada(a)}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def espn() -> None:
    from espn import dias
    pasta = DADOS / "espn"
    pasta.mkdir(parents=True, exist_ok=True)
    # dias de jogo pelos CSV do football-data (todas as temporadas da ESPN estão lá), mais o dia seguinte
    # (jogo à noite pode cair no dia seguinte no fuso da ESPN)
    for a in range(2001, 2026):
        arq = pasta / f"eng1_{a}.json"
        if arq.exists():
            continue
        cod = f"{str(a)[-2:]}{str(a + 1)[-2:]}"
        lista = set()
        with (DADOS / "football-data" / f"E0_{cod}.csv").open(encoding="utf-8-sig", errors="replace") as f:
            for x in csv.DictReader(f):
                if not x.get("Date"):
                    continue
                d, m, y = x["Date"].split("/")
                y = int(y) + (2000 if len(y) == 2 else 0)
                lista.add(date(y, int(m), int(d)))
        js = dias("eng.1", sorted(lista), CACHE / "espn-europa")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"espn {temporada(a)}: {len(js)} jogos, {sum(1 for j in js if j['lances'])} com lances", flush=True)


def bdfutbol() -> None:
    """BDFutbol (bdfutbol.com): página de cada temporada desde 1960/61 (/es/t/teng1960-61.html), com data, clubes, placar,
    estádio e árbitro de cada jogo (nome completo). Em data/coleta/eng-1/bdfutbol/."""
    for a in TEMPORADAS:
        if a < 1960:
            continue
        nome = f"teng{a}-{str(a + 1)[-2:]}.html"
        d = pegar(f"https://www.bdfutbol.com/es/t/{nome}", DADOS / "bdfutbol" / nome, espera=2.0)
        print(f"bdfutbol {nome}: {len(d or b'')} bytes", flush=True)


# PE-55 (25/12/2026): temporadas em que faltam a hora da ESPN e a do football-data e o ogol tem a hora; o calendário
# do transfermarkt confere a do ogol
TM_HORAS = ("GB1", (1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000))


def calendario_horas(texto: str) -> list[dict]:
    """Jogos do calendário do transfermarkt (gesamtspielplan) com a hora: a hora vem na linha do 1º jogo de cada horário
    ("3:30 PM", na página em inglês, no horário da Europa Central) e fica em branco nos jogos seguintes do mesmo horário;
    numa data nova sem hora, o jogo fica sem hora. O 12:00 AM (00:00) é a hora desconhecida."""
    import html
    import re
    res, data, hora = [], None, None
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", texto, re.S):
        d = re.search(r'class="hide-for-small">[^<]*<a href="[^"]*datum/(\d{4}-\d{2}-\d{2})', tr)
        if d:
            data, hora = d.group(1), None
        h = re.search(r"(\d{1,2}):(\d{2})\s*(AM|PM)", tr)
        if h:
            hora = f"{int(h.group(1)) % 12 + (12 if h.group(3) == 'PM' else 0):02d}:{h.group(2)}"
        m = (re.search(r'class="ergebnis-link" id="(\d+)"[^>]*>\s*(\d+):(\d+)\s*<', tr)
             or re.search(r'<a [^>]*href="[^"]*/spielbericht/(\d+)"[^>]*>\s*(\d+):(\d+)\s*<', tr))
        if not m:
            continue
        times = re.findall(r'<a title="([^"]+)" href="[^"]*/spielplan/verein/', tr)
        res.append({"id": m.group(1), "data": data, "hora": hora, "m": html.unescape(times[0]) if times else "",
                    "v": html.unescape(times[-1]) if len(times) > 1 else "", "gm": int(m.group(2)), "gv": int(m.group(3))})
    return res


def tm_horas() -> None:
    """Calendário do transfermarkt com a hora de cada jogo, para conferir a hora do ogol onde ela falta (PE-55,
    25/12/2026). As páginas ficam em data/cache/tm-eng-1/cal/<ano>.html; os jogos (código, data, hora como na página, no
    horário da Europa Central, clubes e placar), em data/coleta/eng-1/transfermarkt/horas_<ano>.json."""
    comp, anos = TM_HORAS
    for a in anos:
        d = pegar(f"https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/{comp}?saison_id={a}",
                  CACHE / "tm-eng-1" / "cal" / f"{a}.html", espera=3.0)
        jogos = calendario_horas((d or b"").decode("utf-8", "replace"))
        destino = DADOS / "transfermarkt" / f"horas_{a}.json"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text("[\n" + ",\n".join(json.dumps(j, ensure_ascii=False) for j in jogos) + "\n]\n", encoding="utf-8")
        print(f"transfermarkt {a}: {len(jogos)} jogos, {sum(1 for j in jogos if j['hora'])} com hora", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:   # "ogol=1888-1914" passa a faixa de temporadas
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
