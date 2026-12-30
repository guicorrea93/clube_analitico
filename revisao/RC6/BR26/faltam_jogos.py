"""BR26: jogos que faltam na edição: por clube, o maior J de qualquer tabela publicada da edição (tabelas_publicadas.csv)
contra os jogos do clube na edição inteira no pacote (8e11eb4a8). Lista edições com 2+ clubes a menos; compara com a base do site."""
import sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR26")
from comum import *
def falta(c, s):
    n = Counter()
    for r in show(c, s, "partidas.csv"):
        n[(r["temporada"], r["mandante"])] += 1; n[(r["temporada"], r["visitante"])] += 1
    mx = {}
    for t in show(c, s, "tabelas_publicadas.csv"):
        if t["jogos"].isdigit() and t["clube"]: mx[(t["temporada"], t["clube"])] = max(mx.get((t["temporada"], t["clube"]), 0), int(t["jogos"]))
    res = defaultdict(list)
    for (te, cl), j in mx.items():
        if j > n[(te, cl)]: res[te].append((cl, j, n[(te, cl)]))
    return {te: l for te, l in res.items() if len(l) >= 2 and sum(j - k for _, j, k in l) >= 4}
tot = 0
for s in LIGAS:
    a, b = falta(SITE[s], s), falta(ATUAL, s)
    for te in sorted(b):
        l = sorted(b[te], key=lambda x: x[1] - x[2], reverse=True); tot += 1
        print(f"{s} {te} {'(igual no site)' if te in a else '(NOVO contra o site)'} ~{sum(j-k for _, j, k in l)/2:.0f} jogos: " + "; ".join(f"{c} {j}/{k}" for c, j, k in l[:5]))
    for te in sorted(set(a) - set(b)): print(f"{s} {te} resolvido contra o site")
print("edições:", tot)
