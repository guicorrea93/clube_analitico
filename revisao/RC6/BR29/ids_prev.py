"""BR29: partida_id que mudam de jogo (mandante, visitante ou data) do 8e11eb4a8 (o que a revisão viu) ao 596e7d9d7."""
import sys, collections
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR29")
from comum import *
tot = 0
for slug in LIGAS:
    a = {p["id"]: p for p in show(PREV, slug, "partidas.csv")}; b = {p["id"]: p for p in show(ATUAL, slug, "partidas.csv")}
    c = collections.Counter()
    for i in set(a) & set(b):
        if (a[i]["mandante"], a[i]["visitante"], a[i]["data"]) != (b[i]["mandante"], b[i]["visitante"], b[i]["data"]): c[i[:4]] += 1
    nov, sm = len(set(b) - set(a)), len(set(a) - set(b)); tot += sum(c.values())
    if c or nov or sm: print(slug, dict(sorted(c.items())), "novos", nov, "sumidos", sm)
print("Total", tot)
