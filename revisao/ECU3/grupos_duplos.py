"""Clube com jogos em 2 grupos da mesma fase (sinal de 2 clubes homônimos juntados). Uso: python -I revisao/ECU3/grupos_duplos.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
s = sys.argv[1] if len(sys.argv) > 1 else "ecu-3"
g = defaultdict(set); n = defaultdict(int)
for j in csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")):
    for x in (j["mandante"], j["visitante"]):
        if j["grupo"]: g[(j["temporada"], j["fase"], x)].add(j["grupo"])
        n[(j["temporada"], j["fase"], x)] += 1
for k, v in sorted(g.items()):
    if len(v) > 1: print(k, sorted(v), n[k], "jogos")
