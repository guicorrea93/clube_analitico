"""Baixa as fontes da 1ª divisão belga (bel-1), 1895/96 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/bel-1/):
  ogol   ogol (zerozero): calendário de cada edição, base dos jogos (rodada oficial, placar e código de cada clube).
         Páginas em data/cache/ogol-bel-1/.
  esd    engsoccerdata (GitHub jalapic/engsoccerdata, GPL >= 2): 1ª divisão de 1995/96 em diante, só para conferência.
         Bruto em data/cache/engsoccerdata-europa/.
  fd     football-data.co.uk, B1.csv de 1995/96 a 2025/26: placar, hora, árbitro, estatísticas e cartões por time.
  rsssf  RSSSF: tabelas finais de 1895/96 a 2007/08 (belghist.html), página de cada temporada depois,
         lista de campeões (belgchamp.html) e de artilheiros (belgtops.html).
  wiki   Wikipédia em inglês: artigo de cada temporada (tabela final, punições), lista de campeões e de artilheiros.
  espn   ESPN (liga bel.1): hora, estádio, público, gols e cartões com minuto, nas temporadas que ela cobre.
  wikiart  Wikipédias fr e nl: artigos de 1946/47 e 1962/63, para os gols do artilheiro (BEL1-005).
  tm_horas  transfermarkt, calendário (1988/89 a 2005/06, 2010/11 e 2015/16): hora de cada jogo, para conferir a do
            ogol (PE-55). Páginas em data/cache/tm-bel-1/cal/.

Uso: python coleta/bel-1/baixar.py ogol esd fd rsssf wiki espn tm_horas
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

FD = range(1995, 2026)


def esd() -> None:
    bruto = CACHE / "engsoccerdata-europa"
    pegar("https://raw.githubusercontent.com/jalapic/engsoccerdata/master/data-raw/belgium.csv", bruto / "belgium.csv")
    pasta = DADOS / "engsoccerdata"
    pasta.mkdir(parents=True, exist_ok=True)
    with (bruto / "belgium.csv").open(encoding="utf-8") as f, (pasta / "belgium_tier1.csv").open("w", encoding="utf-8", newline="") as g:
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
        d = pegar(f"https://www.football-data.co.uk/mmz4281/{cod}/B1.csv", DADOS / "football-data" / f"B1_{cod}.csv", espera=1.5)
        print(f"football-data {cod}: {len((d or b'').splitlines()) - 1} linhas", flush=True)


def rsssf() -> None:
    urls = [rsssf_url(a) for a in TEMPORADAS] + ["https://www.rsssf.org/tablesb/belgchamp.html",
                                                 "https://www.rsssf.org/tablesb/belgtops.html"]
    for url in dict.fromkeys(urls):
        nome = url.rsplit("/", 1)[1]
        d = pegar(url, DADOS / "rsssf" / nome, espera=2.0)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = [wiki_titulo(a) for a in TEMPORADAS] + ["List of Belgian football champions", "Belgian Pro League top scorers"]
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
    # temporadas recentes: as tabelas podem ficar em modelos à parte ("{{2017–18 Belgian First Division A Regular Season
    # table}}", "{{... Championship play-offs table}}"); a 1ª em "<título> (tabela).wiki", as outras em "(tabela 2)", ...
    for a in TEMPORADAS:
        t = wiki_titulo(a)
        if not (pasta / f"{t}.wiki").exists():
            continue
        modelos = re.findall(r"\{\{(\d{4}[–-]\d{2,4} Belgian [A-Za-z' -]+? table)\}\}", (pasta / f"{t}.wiki").read_text(encoding="utf-8"))
        for i, mod in enumerate(dict.fromkeys(modelos), 1):
            arq = pasta / (f"{t} (tabela).wiki" if i == 1 else f"{t} (tabela {i}).wiki")
            if arq.exists():
                continue
            txt = wikitexto("en", f"Template:{mod}", espera=1.5)
            if txt:
                arq.write_text(txt, encoding="utf-8")
                print(f"wiki Template:{mod}: {len(txt)}", flush=True)


def ogol(faixa: str | None = None) -> None:
    """faixa "1895-1930": só essas temporadas (para rodar várias frentes em paralelo)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-bel-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = {int(n[:4]): i for i, n in edicoes("liga-belga", cache)}
    (pasta / "edicoes.json").write_text(json.dumps({temporada(a): eds[a] for a in sorted(eds)}, indent=0), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    # 2026/27 (em andamento): só para saber quem caiu em 2025/26 (clubes da temporada seguinte)
    for a in sorted((a for a in TEMPORADAS + [TEMPORADAS[-1] + 1] if int(ini) <= a <= int(fim)), reverse=True):
        arq = pasta / f"bel1_{a}.json"
        if arq.exists():
            continue
        js = calendario(eds[a], a, cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {temporada(a)}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def espn() -> None:
    """Dias de jogo pelo football-data (a ESPN só responde um dia por vez), mais o dia seguinte."""
    from datetime import timedelta
    from espn import dias
    pasta = DADOS / "espn"
    pasta.mkdir(parents=True, exist_ok=True)
    for a in range(2004, 2026):
        arq = pasta / f"bel1_{a}.json"
        if arq.exists():
            continue
        lista = set()   # dias de jogo pelo football-data (independe do ogol, que demora a baixar)
        cod = f"{str(a)[-2:]}{str(a + 1)[-2:]}"
        for x in csv.DictReader((DADOS / "football-data" / f"B1_{cod}.csv").open(encoding="utf-8-sig", errors="replace")):
            if not x.get("Date"):
                continue
            d_, m_, y_ = x["Date"].split("/")
            d = date(int(y_) + (2000 if len(y_) == 2 else 0), int(m_), int(d_))
            lista |= {d, d + timedelta(days=1)}
        js = dias("bel.1", sorted(lista), CACHE / "espn-europa")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"espn {temporada(a)}: {len(js)} jogos, {sum(1 for j in js if j['lances'])} com lances", flush=True)


def wikiart() -> None:
    """BEL1-005: artigos das temporadas de 1946/47 e 1962/63 nas Wikipédias fr e nl (artilheiro e gols, com a lista dos
    artilheiros da Belgium Soccer History e da KBVB como referência), em data/coleta/bel-1/wikipedia-fr/ e wikipedia-nl/."""
    from wikipedia import wikitexto
    for lingua, titulos in (("fr", ["Championnat de Belgique de football 1946-1947",
                                    "Championnat de Belgique de football 1962-1963"]),
                            ("nl", ["Eerste klasse 1946-47 (voetbal België)", "Eerste klasse 1962-63 (voetbal België)"])):
        pasta = DADOS / f"wikipedia-{lingua}"
        pasta.mkdir(parents=True, exist_ok=True)
        for t in titulos:
            arq = pasta / f"{t}.wiki"
            if arq.exists():
                continue
            txt = wikitexto(lingua, t, espera=3.0)
            if txt is not None:
                arq.write_text(txt, encoding="utf-8")
                print(f"wiki {lingua} {t}: {len(txt)}", flush=True)


# PE-55 (25/12/2026): temporadas em que faltam a hora da ESPN e a do football-data e o ogol tem a hora; o calendário
# do transfermarkt confere a do ogol
TM_HORAS = ("BE1", (1988, 1989, 1994, 1997, 1998, 2004, 2005, 2010, 2015))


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
    25/12/2026). As páginas ficam em data/cache/tm-bel-1/cal/<ano>.html; os jogos (código, data, hora como na página, no
    horário da Europa Central, clubes e placar), em data/coleta/bel-1/transfermarkt/horas_<ano>.json."""
    comp, anos = TM_HORAS
    for a in anos:
        d = pegar(f"https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/{comp}?saison_id={a}",
                  CACHE / "tm-bel-1" / "cal" / f"{a}.html", espera=3.0)
        jogos = calendario_horas((d or b"").decode("utf-8", "replace"))
        destino = DADOS / "transfermarkt" / f"horas_{a}.json"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text("[\n" + ",\n".join(json.dumps(j, ensure_ascii=False) for j in jogos) + "\n]\n", encoding="utf-8")
        print(f"transfermarkt {a}: {len(jogos)} jogos, {sum(1 for j in jogos if j['hora'])} com hora", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:   # "ogol=1895-1930" passa a faixa de temporadas
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
