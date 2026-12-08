"""Baixa as fontes da 1ª divisão escocesa (sco-1), 1890/91 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/sco-1/):
  ogol   ogol (zerozero): calendário de cada edição, base dos jogos (rodada oficial, placar e código de cada clube).
         Páginas em data/cache/ogol-sco-1/.
  esd    engsoccerdata (GitHub jalapic/engsoccerdata, GPL >= 2): 1ª divisão de 1994/95 em diante, só para conferência.
         Bruto em data/cache/engsoccerdata-europa/.
  fd     football-data.co.uk, SC0.csv de 1994/95 a 2025/26: placar, hora, árbitro, estatísticas e cartões por time.
  rsssf  RSSSF: tabelas finais de 1890/91 a 1998/99 (scothist.html), página de cada temporada depois,
         lista de campeões (scotchamp.html) e de artilheiros (scottops.html).
  wiki   Wikipédia em inglês: artigo de cada temporada (tabela final, punições), lista de campeões.
  espn   ESPN (liga sco.1): hora, estádio, público, gols e cartões com minuto, nas temporadas que ela cobre.
  fitbastats  fitbastats.com: resultados de cada clube nas temporadas com data sem ano ou repetida no ogol (SCO1-001,
         SCO1-002). Páginas em data/cache/fitbastats-sco-1/.

Uso: python coleta/sco-1/baixar.py ogol esd fd rsssf wiki espn fitbastats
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
    pegar("https://raw.githubusercontent.com/jalapic/engsoccerdata/master/data-raw/scotland.csv", bruto / "scotland.csv")
    pasta = DADOS / "engsoccerdata"
    pasta.mkdir(parents=True, exist_ok=True)
    with (bruto / "scotland.csv").open(encoding="utf-8") as f, (pasta / "scotland_tier1.csv").open("w", encoding="utf-8", newline="") as g:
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
        d = pegar(f"https://www.football-data.co.uk/mmz4281/{cod}/SC0.csv", DADOS / "football-data" / f"SC0_{cod}.csv", espera=1.5)
        print(f"football-data {cod}: {len((d or b'').splitlines()) - 1} linhas", flush=True)


def rsssf() -> None:
    urls = [rsssf_url(a) for a in TEMPORADAS] + ["https://www.rsssf.org/tabless/scotchamp.html",
                                                 "https://www.rsssf.org/tabless/scottops.html"]
    for url in dict.fromkeys(urls):
        nome = url.rsplit("/", 1)[1]
        d = pegar(url, DADOS / "rsssf" / nome, espera=2.0)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    titulos = [wiki_titulo(a) for a in TEMPORADAS] + ["List of Scottish football champions"]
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
        m = re.search(r"\{\{(\d{4}[–-]\d{2,4} Scottish [A-Za-z ]+? table)\}\}", (pasta / f"{t}.wiki").read_text(encoding="utf-8"))
        if not m:
            continue
        txt = wikitexto("en", f"Template:{m.group(1)}", espera=1.5)
        if txt:
            arq.write_text(txt, encoding="utf-8")
            print(f"wiki Template:{m.group(1)}: {len(txt)}", flush=True)


def ogol(faixa: str | None = None) -> None:
    """faixa "1890-1930": só essas temporadas (para rodar várias frentes em paralelo)."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-sco-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = {int(n[:4]): i for i, n in edicoes("liga-escocesa", cache)}
    (pasta / "edicoes.json").write_text(json.dumps({temporada(a): eds[a] for a in sorted(eds)}, indent=0), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    # 2026/27 (em andamento): só para saber quem caiu em 2025/26 (clubes da temporada seguinte)
    for a in sorted((a for a in TEMPORADAS + [TEMPORADAS[-1] + 1] if int(ini) <= a <= int(fim)), reverse=True):
        arq = pasta / f"sco1_{a}.json"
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
    for a in range(2001, 2026):
        arq = pasta / f"sco1_{a}.json"
        if arq.exists():
            continue
        lista = set()   # dias de jogo pelo football-data (independe do ogol, que demora a baixar)
        cod = f"{str(a)[-2:]}{str(a + 1)[-2:]}"
        for x in csv.DictReader((DADOS / "football-data" / f"SC0_{cod}.csv").open(encoding="utf-8-sig", errors="replace")):
            if not x.get("Date"):
                continue
            d_, m_, y_ = x["Date"].split("/")
            d = date(int(y_) + (2000 if len(y_) == 2 else 0), int(m_), int(d_))
            lista |= {d, d + timedelta(days=1)}
        js = dias("sco.1", sorted(lista), CACHE / "espn-europa")
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"espn {temporada(a)}: {len(js)} jogos, {sum(1 for j in js if j['lances'])} com lances", flush=True)


# fitbastats (SCO1-001, SCO1-002): temporadas com datas sem ano no ogol ("0000-00-00") ou com clube em 2 jogos no mesmo
# dia, e a página de resultados de cada clube que tem subsite lá (o clube sem subsite aparece pelos adversários)
FITBA_TEMPORADAS = [1890, 1891, 1894, 1896, 1912, 1916, 1923, 1924, 1928, 1976, 1977, 1978, 1979, 1983]
FITBA_SLUG = {
    "Aberdeen": "aberdeen", "Airdrieonians": "airdrieonians1878", "Ayr United": "ayrunited", "Celtic": "celtic",
    "Clyde": "clyde", "Clydebank": "clydebank", "Cowdenbeath": "cowdenbeath", "Dumbarton": "dumbarton", "Dundee": "dundee",
    "Dundee United": "dundeeutd", "Falkirk": "falkirk", "Greenock Morton": "morton", "Hamilton Academical": "hamilton",
    "Hearts": "hearts", "Hibernian": "hibs", "Kilmarnock": "kilmarnock", "Leith Athletic": "leith",
    "Motherwell": "motherwell", "Partick Thistle": "partickthistle", "Queen's Park": "queenspark",
    "Raith Rovers": "raithrovers", "Rangers": "rangers", "St Bernard's": "stbernards", "St Johnstone": "stjohnstone",
    "St Mirren": "stmirren", "Third Lanark": "thirdlanark", "Vale of Leven": "valeofleven",
}


def fitbastats() -> None:
    """Resultados de cada clube na temporada (todas as competições; o importador fica com a liga)."""
    import html as html_m
    cache = CACHE / "fitbastats-sco-1"
    pasta = DADOS / "fitbastats"
    pasta.mkdir(parents=True, exist_ok=True)
    base = "https://www.fitbastats.com"
    form = pegar(f"{base}/celtic/team_results_season.php", cache / "form.html", espera=2.0).decode("latin-1")
    ids = {txt: v for v, txt in re.findall(r'option value="(\d+)">(\d{4}/\d{4})', form)}
    for a in FITBA_TEMPORADAS:
        destino = pasta / f"sco1_{a}.json"
        if destino.exists():
            continue
        sid = ids[f"{a}/{a + 1}"]
        with (DADOS / "pacote" / "classificacao_final.csv").open(encoding="utf-8") as f:
            clubes_a = {r["clube"] for r in csv.DictReader(f) if r["temporada"] == temporada(a)}
        res = []
        for nome, slug in FITBA_SLUG.items():
            if nome not in clubes_a:
                continue
            url = (f"{base}/{slug}/team_results_season.php?from={sid}&to={sid}&competition=0&venue=0&opposition=0"
                   f"&type=0")
            pg = pegar(url, cache / f"{slug}_{a}.html", espera=2.0)
            if not pg:
                continue
            t = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", "", pg.decode("latin-1"))
            for tr in re.split(r"<tr[^>]*>", t):
                cels = [html_m.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.split(r"<td[^>]*>", tr)[1:]]
                if len(cels) >= 6 and re.match(r"\d{2}/\d{2}/\d{4}$", cels[0]) and "League" in cels[2]:
                    d, mes, ano = cels[0].split("/")
                    res.append({"clube": nome, "data": f"{ano}-{mes}-{d}", "local": cels[1], "competicao": cels[2],
                                "adversario": cels[3], "resultado": cels[4], "placar": cels[5], "url": url})
        destino.write_text(json.dumps(res, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"fitbastats {a}: {len(res)} linhas ({len(clubes_a & set(FITBA_SLUG))} de {len(clubes_a)} clubes)", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:   # "ogol=1890-1930" passa a faixa de temporadas
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
