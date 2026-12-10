"""RC5/SA1: D-02 'números = soma de todos os jogos': compara J da classificação com os jogos de cada clube no pacote."""
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, sys
from collections import Counter, defaultdict
COMPS = sys.argv[1:] or ["arg-1", "uru-1", "par-1", "chi-1", "col-1", "per-1", "ecu-1"]
for s in COMPS:
    P = f"data/coleta/{s}/pacote/"
    j = defaultdict(Counter)
    for r in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
        if r["resultado_especial"] in ("n/p", "np", "anulado") or (r["gols_mandante"] == "" and not r["resultado_especial"]):
            continue
        j[r["temporada"]][r["mandante"]] += 1
        j[r["temporada"]][r["visitante"]] += 1
    dif = defaultdict(list)
    fonte = {}
    for c in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")):
        t = c["temporada"]
        if t not in j or not c["jogos"]:
            continue
        n = j[t][c["clube"]]
        if n and int(c["jogos"]) != n:
            dif[t].append(f"{c['clube']} {c['jogos']}x{n}")
            fonte[t] = c["fonte"]
    print(f"== {s}: {len(dif)} edições com J da classificação != jogos do pacote")
    for t, l in dif.items():
        print(f"  {t} [{fonte[t][:40]}] {len(l)} clubes: " + "; ".join(l[:4]))
