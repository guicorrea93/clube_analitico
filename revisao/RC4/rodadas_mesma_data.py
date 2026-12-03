"""Rodadas diferentes da mesma fase com a mesma data (data herdada de outra rodada). Lê o pacote. Uso: python -I revisao/RC4/rodadas_mesma_data.py slug"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
r = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
d = defaultdict(lambda: defaultdict(int))
for p in r:
    if p["data"] and p["rodada"]: d[(p["temporada"], p["fase"], p["grupo"], p["data"])][p["rodada"]] += 1
tot = 0
for k, rods in sorted(d.items()):
    if len(rods) > 1 and sum(rods.values()) > 2:
        tot += sum(rods.values())
        print(f"{k[0]} {k[1]} {k[2]} {k[3]}: rodadas {sorted(rods, key=lambda x: int(x) if x.isdigit() else 0)} ({sum(rods.values())} jogos)")
print("jogos:", tot)
