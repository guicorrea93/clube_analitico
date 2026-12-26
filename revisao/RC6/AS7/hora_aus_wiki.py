"""RC6/AS7: aus-1, horas novas (e6a333ca9 -> ad8f8620b) x footballbox das páginas de temporada de clubes na Wikipédia en
(data/cache/revisao/RC6/AS7/enwiki_20*_season.txt; hora local do jogo). Uso: python -I revisao/RC6/AS7/hora_aus_wiki.py"""
import csv, io, re, glob, subprocess, sys, datetime as dt
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
def ler(c, a):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{c}:data/coleta/aus-1/pacote/{a}"], capture_output=True, check=True).stdout.decode("utf-8"))))
A = {p["id"]: p for p in ler("e6a333ca9", "partidas.csv")}
B = [p for p in ler("ad8f8620b", "partidas.csv") if p["temporada"] >= "2005/06"]
MES = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"], 1)}
wiki = []
for f in glob.glob("data/cache/revisao/RC6/AS7/enwiki_20*season.txt"):
    if "Neftchi" in f: continue
    t = open(f, encoding="utf-8").read()
    for b in re.findall(r"\{\{\s*[Ff]ootball ?box(?: collapsible)?(.*?)\n\s*\}\}", t, re.S):
        g = lambda k: (re.search(r"\|\s*" + k + r"\s*=\s*([^\n]*)", b) or [None, ""])[1]
        d = re.search(r"(\d{1,2}) (\w+) (\d{4})", g("date")); h = re.search(r"(\d{1,2})[:.](\d\d)\s*(am|pm|AM|PM)?", g("time"))
        sc = re.search(r"(\d+)\s*[–:-]\s*(\d+)", g("score"))
        if not (d and h and sc) or d.group(2).lower() not in MES: continue
        hh = int(h.group(1)) % 12 + (12 if (h.group(3) or "").lower() == "pm" else 0) if h.group(3) else int(h.group(1))
        wiki.append((dt.date(int(d.group(3)), MES[d.group(2).lower()], int(d.group(1))), f"{hh:02d}:{h.group(2)}", int(sc.group(1)), int(sc.group(2)), re.sub(r"\W", "", g("team1"))[:30]))
print(f"footballbox lidos: {len(wiki)}")
c = Counter(); ex = []
for p in B:
    if not p["hora"]: continue
    novo = p["id"] in A and not A[p["id"]]["hora"]
    w = [x for x in wiki if x[0].isoformat() == p["data"] and x[2] == int(p["gols_mandante"]) and x[3] == int(p["gols_visitante"])]
    if not w: continue
    k = "nova" if novo else "antiga"
    if any(x[1] == p["hora"] for x in w):
        c[k + " igual"] += 1; c[k + " igual em " + p["data"][5:7]] += 1
    else:
        c[k + " diferente"] += 1
        if len(ex) < 15: ex.append(f"{k} {p['id']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: pacote {p['hora']}, wiki {[x[1] for x in w]}")
print(dict(c)); print("\n".join(ex))
