"""RC6/AS7: uzb-1 (75e72a94e): público e estádio novos x footballbox das páginas de temporada (Wikipédia en, 2018-2026:
data/coleta/uzb-1/wikipedia/clubes/*_season.txt e data/cache/revisao/RC6/AS7/enwiki_*_Neftchi_season.txt)."""
import html, csv, io, re, glob, subprocess, sys, datetime as dt
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
P = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", "75e72a94e:data/coleta/uzb-1/pacote/partidas.csv"], capture_output=True, check=True).stdout.decode("utf-8"))))
P0 = {p["id"]: p for p in csv.DictReader(io.StringIO(subprocess.run(["git", "show", "03959f53d:data/coleta/uzb-1/pacote/partidas.csv"], capture_output=True, check=True).stdout.decode("utf-8")))}
MES = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"], 1)}
W = []
fs = [f for f in glob.glob("data/coleta/uzb-1/wikipedia/clubes/20*_season.txt") if int(f.split("\\")[-1].split("/")[-1][:4]) >= 2018] + glob.glob("data/cache/revisao/RC6/AS7/enwiki_*_Neftchi_season.txt")
for f in fs:
    t = html.unescape(open(f, encoding="utf-8").read())
    for b in re.findall(r"\{\{\s*[Ff]ootball ?box(?: collapsible)?(.*?)\n\s*\}\}", t, re.S):
        g = lambda k: (re.search(r"\|\s*" + k + r"\s*=\s*([^\n]*)", b) or [None, ""])[1]
        d = re.search(r"(\d{1,2}) (\w+) (\d{4})", g("date")); sc = re.search(r"(\d+)\s*[–:-]\s*(\d+)", g("score"))
        if not (d and sc) or d.group(2).lower() not in MES: continue
        at = re.sub(r"[^\d]", "", g("attendance"))
        W.append((dt.date(int(d.group(3)), MES[d.group(2).lower()], int(d.group(1))).isoformat(), int(sc.group(1)), int(sc.group(2)), int(at) if at else None, g("stadium")))
print(f"footballbox lidos: {len(W)}")
c = Counter(); ex = []
for p in P:
    if not p["publico"] or P0[p["id"]]["publico"]: continue
    w = [x for x in W if x[0] == p["data"] and (x[1], x[2]) == (int(p["gols_mandante"]), int(p["gols_visitante"])) and x[3]]
    if not w: c["sem wiki"] += 1; continue
    if any(abs(x[3] - int(p["publico"])) <= 0 for x in w): c["igual"] += 1
    else:
        c["diferente"] += 1
        if len(ex) < 12: ex.append(f"{p['id']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: pacote {p['publico']} ({p['estadio']}), wiki {[(x[3], x[4][:40]) for x in w]}")
print("público novo x wiki:", dict(c)); print("\n".join(ex))
