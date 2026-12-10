"""Revisão PAR2: calendário do transfermarkt (PAR2, saison_id 2024 = Intermedia 2025) x pacote (Wikipédia).
O transfermarkt mostra a hora na Europa: jogo da noite no Paraguai cai no dia seguinte (diferença de 1 dia = mesma data local)."""
import csv, re, html, sys, datetime as dt
sys.stdout.reconfigure(encoding="utf-8")
ANO, ARQ = sys.argv[1], sys.argv[2]
t = open(ARQ, encoding="utf-8").read()
linhas = []
data = None
for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
    d = re.search(r"datum/(\d{4}-\d\d-\d\d)", tr)
    if d: data = d.group(1)
    m = re.search(r'hauptlink">(?:<span[^>]*>[^<]*</span>(?:&nbsp;)*)?<a title="([^"]+)".*?class="ergebnis-link"[^>]*>([^<]+)</a>.*?<a title="([^"]+)"', tr, re.S)
    if m:
        res = m.group(2).strip()
        g = re.match(r"(\d+):(\d+)", res)
        linhas.append((data, html.unescape(m.group(1)), html.unescape(m.group(3)), (int(g.group(1)), int(g.group(2))) if g else res))
NOMES = {}
for c in csv.DictReader(open("revisao/PAR2/tm_nomes.csv", encoding="utf-8")): NOMES[c["tm"]] = c["clube"]
P = {}
for r in csv.DictReader(open("data/coleta/par-2/pacote/partidas.csv", encoding="utf-8")):
    if r["temporada"] == ANO: P.setdefault((r["mandante"], r["visitante"]), []).append(r)
falta = sorted({x for l in linhas for x in (l[1], l[2]) if x not in NOMES})
if falta: print("nomes sem mapa:", falta); sys.exit()
n = pl = d0 = d1 = 0
for data, m, v, res in linhas:
    cm, cv = NOMES[m], NOMES[v]
    rs = P.get((cm, cv))
    if not rs: print("sem par no pacote:", data, cm, cv, res); continue
    r = rs[0]; n += 1
    gp = (int(r["gols_mandante"]), int(r["gols_visitante"])) if r["gols_mandante"] else None
    if gp == res: pl += 1
    else: print("PLACAR", cm, "x", cv, "pacote", gp, r["data"], r["observacao"][:60], "| tm", res, data)
    if r["data"] and data:
        dd = (dt.date.fromisoformat(data) - dt.date.fromisoformat(r["data"])).days
        if dd == 0: d0 += 1
        elif dd == 1: d1 += 1
        else: print("DATA", cm, "x", cv, "pacote", r["data"], "| tm", data)
print(f"{ANO}: tm {len(linhas)} jogos; casados {n}; placar igual {pl}; data igual {d0}; +1 dia (fuso) {d1}")
