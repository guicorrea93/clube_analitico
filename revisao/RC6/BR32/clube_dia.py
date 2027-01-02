"""BR26: casos clube-dia (mesmo clube com 2+ jogos no mesmo dia) na base e no 8e11eb4a8; os novos. Uso: clube_dia.py site|f0"""
import sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR32")
from comum import *
MODO = sys.argv[1]
def casos(c, s):
    k = Counter()
    for p in show(c, s, "partidas.csv"):
        if p["data"]: k[(p["data"], p["mandante"])] += 1; k[(p["data"], p["visitante"])] += 1
    return {x for x, v in k.items() if v > 1}
for s in LIGAS:
    base = SITE[s] if MODO == "site" else PREV
    a, b = casos(base, s), casos(ATUAL, s)
    print(s, len(a), "->", len(b), "| novos:", sorted(b - a), "| saíram:", sorted(a - b)[:6])
