# -*- coding: utf-8 -*-
"""RC6/AS29: jogos "awd" sem placar no partidas.csv (arquivo local extraído do commit): com vencedor (deviam ser wo_m/wo_v
pela regra da coleta Ásia e pela D-229) x derrota dos dois. Uso: python revisao/RC6/AS29/awd.py <partidas.csv>"""
import csv, sys, re
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
c = Counter(); por = Counter(); ex = []
for p in csv.DictReader(open(sys.argv[1], encoding="utf-8", errors="replace")):
    if p["resultado_especial"] != "awd" or p["gols_mandante"] != "":
        continue
    o = p["observacao"]
    if re.search(r"aos dois|both|loss to both|0-0 loss", o, re.I):
        k = "derrota dos dois"
    elif re.search(r"W\.O\. para|vitória dada|win to|awarded to", o, re.I):
        k = "com vencedor"
    else:
        k = "?"
    c[k] += 1
    if k == "com vencedor": por[p["temporada"]] += 1
    if k != "derrota dos dois" and len(ex) < 400: ex.append(f"  {k}: {p['id']} {p['mandante']} x {p['visitante']} | {o[:150]}")
print(dict(c)); print("com vencedor por temporada:", dict(sorted(por.items())))
print("\n".join(ex))
