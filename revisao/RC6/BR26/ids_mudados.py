"""RC5-481: partida_id que apontam para outro jogo (mandante, visitante ou data) contra a base; novos e sumidos.
Uso: python revisao/RC6/BR26/ids_mudados.py [site|f0]"""
import sys, collections
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "revisao/RC6/BR26")
from comum import *
modo = sys.argv[1] if len(sys.argv) > 1 else "site"
tot = 0; totn = 0; tots = 0
for slug in LIGAS:
    base = SITE[slug] if modo == "site" else F0
    a = {p["id"]: p for p in show(base, slug, "partidas.csv")}
    b = {p["id"]: p for p in show(ATUAL, slug, "partidas.csv")}
    f = lambda p: (p["mandante"], p["visitante"], p["data"])
    c = collections.Counter(i[:4] for i in a if i in b and f(a[i]) != f(b[i]))
    novos = sorted(set(b) - set(a)); sum_ = sorted(set(a) - set(b))
    n = sum(c.values()); tot += n; totn += len(novos); tots += len(sum_)
    if n or novos or sum_:
        print(f"{slug} (base {base}): {n} | " + ", ".join(f"{k} {v}" for k, v in sorted(c.items())) +
              (f" | novos {len(novos)} {novos}" if novos else "") + (f" | sumidos {len(sum_)} {sum_}" if sum_ else ""))
print("TOTAL", tot, "novos", totn, "sumidos", tots)
