"""RC5-486: gols_texto com nota da página ('dates', 'results', 'unknown', 'missing', 'desconhecid') em todas as ligas, f0 x 8e11eb4a8;
e os gols_texto que mudaram (f0 x 8e11eb4a8)."""
import sys, re
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR26")
from comum import *
P = re.compile(r"dates|results|unknown|missing|desconhecid|not known|n[ãa]o se sabe", re.I)
for s in LIGAS:
    for c in (F0, ATUAL):
        for r in show(c, s, "partidas.csv"):
            if P.search(r["gols_texto"] or ""): print(c, s, r["id"], r["mandante"], r["visitante"], "|", r["gols_texto"][:160])
    a = {r["id"]: r for r in show(F0, s, "partidas.csv")}
    for r in show(ATUAL, s, "partidas.csv"):
        x = a.get(r["id"])
        if x and x["gols_texto"] != r["gols_texto"]:
            print("MUDOU", s, r["id"], r["mandante"], r["visitante"], "|", repr(x["gols_texto"][:300]), "=>", repr(r["gols_texto"][:300]))
