"""RC5/CC2: clube com 2+ jogos no mesmo dia, e jogos sem data, no PACOTE atual. Uso: python -I revisao/RC5/CC2/mesmo_dia_pacote.py slug [--sem-data]"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
P = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8", newline="")))
d = defaultdict(list)
for p in P:
    if p["data"]:
        for c in (p["mandante"], p["visitante"]):
            d[(p["temporada"], p["data"], c)].append(p)
for (t, dt, c), js in sorted(d.items()):
    if len(js) > 1:
        print(t, dt, c)
        for j in js:
            print("    ", j["fase"], j["grupo"], "r", j["rodada"], j["mandante"], j["gols_mandante"], "x", j["gols_visitante"], j["visitante"], j["fonte_id"], j["observacao"][:60])
if "--sem-data" in sys.argv:
    from collections import Counter
    c = Counter((p["temporada"], p["fase"]) for p in P if not p["data"])
    for k, v in sorted(c.items()): print("sem data:", k, v)
