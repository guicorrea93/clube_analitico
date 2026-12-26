"""Baixa as fontes da 1ª divisão alemã (ger-1), 1963/64 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/ger-1/):
  esd    engsoccerdata (GitHub jalapic/engsoccerdata, GPL >= 2): todos os jogos da 1ª divisão, 1963/64-2024/25.
         Bruto em data/cache/engsoccerdata-europa/.
  fd     football-data.co.uk, D1.csv de 1993/94 a 2025/26: placar, hora, árbitro, estatísticas e cartões por time.
  rsssf  RSSSF: uma página por temporada, com a tabela final e a matriz de resultados.
  wiki   Wikipédia em inglês: artigo de cada temporada (tabela final, punições), lista de campeões e de artilheiros.
  ogol   ogol: calendário de cada edição (rodada oficial e código de cada clube). Páginas em data/cache/ogol-ger-1/.
  espn   ESPN (liga ger.1), 2001/02 em diante: hora, estádio, público, gols e cartões com minuto.
  fichas ogol: ficha dos jogos sem autor (lista do importador, fichas_pendentes.json; DE-010).
  tm     transfermarkt: ficha dos jogos que seguem sem autor (lista do importador, tm_pendentes.json; DE-010).

  tm_horas  transfermarkt, calendário de 1963/64 e de 1980/81 a 2000/01: hora de cada jogo, para conferir a do ogol
         (PE-55). Páginas em data/cache/tm-ger-1/cal/.

Uso: python coleta/ger-1/baixar.py esd fd rsssf wiki ogol espn tm_horas (depois do importador: fichas tm)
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


def esd() -> None:
    bruto = CACHE / "engsoccerdata-europa"
    pegar("https://raw.githubusercontent.com/jalapic/engsoccerdata/master/data-raw/germany.csv", bruto / "germany.csv")
    pasta = DADOS / "engsoccerdata"
    pasta.mkdir(parents=True, exist_ok=True)
    with (bruto / "germany.csv").open(encoding="utf-8") as f, (pasta / "germany_tier1.csv").open("w", encoding="utf-8", newline="") as g:
        r = csv.DictReader(f)
        w = csv.DictWriter(g, fieldnames=r.fieldnames)
        w.writeheader()
        n = 0
        for x in r:
            if x["tier"] == "1":
                w.writerow(x); n += 1
    print(f"engsoccerdata: {n} jogos da 1ª divisão")


def fd() -> None:
    for a in range(1993, 2026):
        cod = f"{str(a)[-2:]}{str(a + 1)[-2:]}"
        d = pegar(f"https://www.football-data.co.uk/mmz4281/{cod}/D1.csv", DADOS / "football-data" / f"D1_{cod}.csv", espera=1.5)
        print(f"football-data {cod}: {len((d or b'').splitlines()) - 1} linhas", flush=True)


def rsssf() -> None:
    urls = [rsssf_url(a) for a in TEMPORADAS] + ["https://www.rsssf.org/tablesd/duittops.html"]   # + lista de artilheiros
    for url in dict.fromkeys(urls):
        nome = url.rsplit("/", 1)[1]
        d = pegar(url, DADOS / "rsssf" / nome, espera=2.0)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = [wiki_titulo(a) for a in TEMPORADAS] + ["List of German football champions", "List of Bundesliga top scorers"]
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
    # temporadas recentes: a tabela fica num modelo à parte ("{{2024–25 Bundesliga table}}"), guardado como "<título> (tabela).wiki"
    for a in TEMPORADAS:
        t = wiki_titulo(a)
        arq = pasta / f"{t} (tabela).wiki"
        if arq.exists() or not (pasta / f"{t}.wiki").exists():
            continue
        m = re.search(r"\{\{(\d{4}[–-]\d{2} Bundesliga table)\}\}", (pasta / f"{t}.wiki").read_text(encoding="utf-8"))
        if not m:   # o nome do modelo pode vir com hífen ("{{2022-23 Bundesliga table}}")
            continue
        txt = wikitexto("en", f"Template:{m.group(1)}", espera=1.5)
        if txt:
            arq.write_text(txt, encoding="utf-8")
            print(f"wiki Template:{t} table: {len(txt)}", flush=True)


def ogol(faixa: str | None = None) -> None:
    """faixa "1963-1990": só essas temporadas (para rodar várias frentes em paralelo)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-ger-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = {int(n[:4]): i for i, n in edicoes("bundesliga", cache)}
    (pasta / "edicoes.json").write_text(json.dumps({temporada(a): eds[a] for a in sorted(eds)}, indent=0), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for a in sorted((a for a in TEMPORADAS if int(ini) <= a <= int(fim)), reverse=True):
        arq = pasta / f"ger1_{a}.json"
        if arq.exists():
            continue
        js = calendario(eds[a], a, cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {temporada(a)}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def espn() -> None:
    from espn import dias
    pasta = DADOS / "espn"
    pasta.mkdir(parents=True, exist_ok=True)
    # dias de jogo pelos CSV do football-data, mais o dia seguinte (jogo à noite pode cair no dia seguinte em UTC)
    for a in range(2001, 2026):
        arq = pasta / f"ger1_{a}.json"
        if arq.exists():
            continue
        cod = f"{str(a)[-2:]}{str(a + 1)[-2:]}"
        lista = set()
        with (DADOS / "football-data" / f"D1_{cod}.csv").open(encoding="utf-8-sig", errors="replace") as f:
            for x in csv.DictReader(f):
                if not x.get("Date"):
                    continue
                d, m, y = x["Date"].split("/")
                y = int(y) + (2000 if len(y) == 2 else 0)
                lista.add(date(y, int(m), int(d)))
        js = dias("ger.1", sorted(lista), CACHE / "espn-europa")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"espn {temporada(a)}: {len(js)} jogos, {sum(1 for j in js if j['lances'])} com lances", flush=True)



def antigo() -> None:
    """Era antiga (1902/03-1962/63, antes da Bundesliga): página da RSSSF de cada temporada (tablesd/duit1903.html ...
    duit1963.html, pelo ano final: fase final do campeonato alemão e ligas regionais) e o artigo da Wikipédia em inglês
    ("1902–03 German football championship"). Em data/coleta/ger-1/rsssf/ e wikipedia/."""
    from wikipedia import wikitexto
    for f in range(1903, 1964):
        nome = f"duit{f}.html"
        d = pegar(f"https://www.rsssf.org/tablesd/{nome}", DADOS / "rsssf" / nome, espera=2.0)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    pasta = DADOS / "wikipedia"
    for a in range(1902, 1963):
        t = f"{a}–{str(a + 1)[-2:] if (a + 1) % 100 else a + 1} German football championship"
        arq = pasta / (t + ".wiki")
        if arq.exists():
            continue
        txt = wikitexto("en", t, espera=1.5)
        if txt:
            arq.write_text(txt, encoding="utf-8")
        print(f"wiki {t}: {len(txt or '')}", flush=True)

def wikide() -> None:
    """Wikipédia em alemão: artigo de cada temporada da Bundesliga ("Fußball-Bundesliga 1981/82"), para a Relegation
    (revisão DE-012). Em data/coleta/ger-1/wikipedia-de/."""
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia-de"
    pasta.mkdir(parents=True, exist_ok=True)
    for a in TEMPORADAS:
        t = f"Fußball-Bundesliga {a}/{str(a + 1)[-2:] if (a + 1) % 100 else a + 1}"
        arq = pasta / f"{t.replace('/', '-')}.wiki"
        if arq.exists():
            continue
        txt = wikitexto("de", t, espera=1.5)
        if txt:
            arq.write_text(txt, encoding="utf-8")
        print(f"wiki de {t}: {len(txt or '')}", flush=True)


def fichas() -> None:
    """Ficha do ogol dos jogos com gols e sem autor (a ESPN falta ou não fecha), listados pelo importador em
    data/coleta/ger-1/fichas_pendentes.json (revisão DE-010). Em data/cache/ogol-ger-1/fichas/."""
    arq = DADOS / "fichas_pendentes.json"
    if not arq.exists():
        return
    for oid in json.loads(arq.read_text(encoding="utf-8")):
        d = pegar(f"https://www.ogol.com.br/jogo.php?id={oid}", CACHE / "ogol-ger-1" / "fichas" / f"{oid}.html", espera=2.0)
        print(f"ficha ogol {oid}: {len(d or b'')} bytes", flush=True)


def tm() -> None:
    """Ficha do transfermarkt dos jogos que seguem sem autor (DE-010), listados pelo importador em
    data/coleta/ger-1/tm_pendentes.json. Calendário e fichas em data/cache/tm-ger-1/."""
    import transfermarkt
    arq = DADOS / "tm_pendentes.json"
    if arq.exists():
        transfermarkt.baixar(json.loads(arq.read_text(encoding="utf-8")), CACHE / "tm-ger-1", "L1", pegar)


# PE-55 (25/12/2026): temporadas em que faltam a hora da ESPN e a do football-data e o ogol tem a hora; o calendário
# do transfermarkt confere a do ogol
TM_HORAS = ("L1", (1963, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000))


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
    25/12/2026). As páginas ficam em data/cache/tm-ger-1/cal/<ano>.html; os jogos (código, data, hora como na página, no
    horário da Europa Central, clubes e placar), em data/coleta/ger-1/transfermarkt/horas_<ano>.json."""
    comp, anos = TM_HORAS
    for a in anos:
        d = pegar(f"https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/{comp}?saison_id={a}",
                  CACHE / "tm-ger-1" / "cal" / f"{a}.html", espera=3.0)
        jogos = calendario_horas((d or b"").decode("utf-8", "replace"))
        destino = DADOS / "transfermarkt" / f"horas_{a}.json"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text("[\n" + ",\n".join(json.dumps(j, ensure_ascii=False) for j in jogos) + "\n]\n", encoding="utf-8")
        print(f"transfermarkt {a}: {len(jogos)} jogos, {sum(1 for j in jogos if j['hora'])} com hora", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:   # "ogol=1963-1990" passa a faixa de temporadas
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
