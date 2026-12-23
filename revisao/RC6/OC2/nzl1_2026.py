# RC6/OC2: nzl-1 2026 — tabelas recalculadas dos jogos do pacote x tabelas_publicadas; final; datas; mandos. Só leitura.
import csv, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
P = [p for p in csv.DictReader(open("data/coleta/nzl-1/pacote/partidas.csv", encoding="utf-8-sig")) if p["temporada"] == "2026"]
T = [t for t in csv.DictReader(open("data/coleta/nzl-1/pacote/tabelas_publicadas.csv", encoding="utf-8-sig")) if t["temporada"] == "2026"]
print("jogos", len(P), Counter((p["fase"], p["grupo"]) for p in P))
print("sem data", sum(1 for p in P if not p["data"]), "datas", min(p["data"] for p in P if p["data"]), max(p["data"] for p in P if p["data"]))
print("fontes", Counter(p["fonte"] for p in P))
tab = defaultdict(lambda: [0] * 6)
for p in P:
    if p["fase"] == "Final":
        print("FINAL:", p["data"], p["mandante"], p["gols_mandante"], "-", p["gols_visitante"], p["visitante"], "pen", p["penaltis_mandante"], p["penaltis_visitante"], p["estadio"], p["cidade"], "|", p["observacao"])
        continue
    gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
    for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
        t = tab[(p["fase"], p["grupo"], c)]
        t[0] += 1; t[1] += a > b; t[2] += a == b; t[3] += a < b; t[4] += a; t[5] += b
dif = 0
for t in T:
    x = tab.get((t["fase"], t["grupo"], t["clube"]))
    pub = [int(t[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
    if x != pub:
        dif += 1
        print("DIFERE", t["fase"], t["grupo"], t["clube"], "pacote", x, "publicada", pub)
print("linhas publicadas", len(T), "diferentes", dif)
# pares repetidos / mando
par = Counter((p["fase"], p["grupo"], p["mandante"], p["visitante"]) for p in P)
print("mando repetido:", [k for k, n in par.items() if n > 1])
for p in P:
    if {p["mandante"], p["visitante"]} == {"Auckland FC Reserves", "Birkenhead United"}:
        print("AFC Res x Birkenhead:", p["fase"], p["data"], p["mandante"], p["gols_mandante"], "-", p["gols_visitante"], p["visitante"], p["fonte"], "|", p["observacao"][:120])
