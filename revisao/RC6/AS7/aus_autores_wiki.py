"""RC6/AS7: aus-1 (ad8f8620b): autores dos gols x footballbox das páginas de temporada de clubes (Wikipédia en, 2005/06 a 2007/08;
data/cache/revisao/RC6/AS7/enwiki_20*_season.txt). Compara minutos e sobrenomes. Uso: python -I revisao/RC6/AS7/aus_autores_wiki.py"""
import csv, io, re, glob, html, subprocess, sys, datetime as dt, unicodedata
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
def ler(a):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"ad8f8620b:data/coleta/aus-1/pacote/{a}"], capture_output=True, check=True).stdout.decode("utf-8"))))
P = [p for p in ler("partidas.csv") if p["temporada"] >= "2005/06"]
G = defaultdict(list)
for g in ler("gols.csv"): G[g["partida_id"]].append(g)
MES = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"], 1)}
def sob(n):
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    n = re.sub(r"\[\[([^|\]]*\|)?([^\]]*)\]\]", r"\2", n); n = re.sub(r"[^a-z ]", "", n).split()
    return n[-1][:5] if n else ""
W = []
for f in glob.glob("data/cache/revisao/RC6/AS7/enwiki_20*season.txt"):
    if "Neftchi" in f: continue
    t = html.unescape(open(f, encoding="utf-8").read())
    for b in re.findall(r"\{\{\s*[Ff]ootball ?box(?: collapsible)?(.*?)\n\s*\}\}", t, re.S):
        g = lambda k: (re.search(r"\|\s*" + k + r"\s*=\s*([^\n]*)", b) or [None, ""])[1]
        d = re.search(r"(\d{1,2}) (\w+) (\d{4})", g("date")); sc = re.search(r"(\d+)\s*[–:-]\s*(\d+)", g("score"))
        if not (d and sc) or d.group(2).lower() not in MES: continue
        gols = []
        for lado in ("goals1", "goals2"):
            for nome, mins in re.findall(r"([^{}<>]+?)\s*\{\{\s*goal\s*\|([^}]*)\}\}", g(lado)):
                for m in re.findall(r"(\d+)(?:\+\d+)?", mins): gols.append((int(m), sob(nome)))
        W.append((dt.date(int(d.group(3)), MES[d.group(2).lower()], int(d.group(1))).isoformat(), int(sc.group(1)), int(sc.group(2)), sorted(gols)))
c = Counter(); ex = []
for p in P:
    if p["id"] not in G: continue
    w = [x for x in W if x[0] == p["data"] and (x[1], x[2]) == (int(p["gols_mandante"]), int(p["gols_visitante"])) and len(x[3]) == x[1] + x[2]]
    if not w: continue
    mp = sorted((int(g["minuto"] or -1), sob(g["jogador"])) for g in G[p["id"]])
    mw = w[0][3]
    okm = all(abs(a[0] - b[0]) <= 1 for a, b in zip(mp, mw)); oks = sum(a[1] == b[1] for a, b in zip(mp, mw))
    c["jogos"] += 1; c["minutos iguais"] += okm; c["gols"] += len(mp); c["sobrenome igual"] += oks
    if (not okm or oks < len(mp)) and len(ex) < 12: ex.append(f"{p['id']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} ({Counter(g['fonte'] for g in G[p['id']])}): pacote {mp} | wiki {mw}")
print(dict(c)); print("\n".join(ex))
