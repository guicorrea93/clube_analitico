"""RC6/SA5 (ARG3-021): fases.csv da arg-3 — a ordem das fases x a 1ª data dos jogos de cada fase (fase que começa
antes de uma fase de ordem menor = fora de ordem). Só leitura."""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1] if len(sys.argv) > 1 else "arg-3"
P = f"data/coleta/{slug}/pacote/"
ini = defaultdict(dict)
for p in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
    if p["data"]:
        d = ini[p["temporada"]]
        d[p["fase"]] = min(d.get(p["fase"], "9999"), p["data"])
fases = defaultdict(list)
for r in csv.DictReader(open(P + "fases.csv", encoding="utf-8")):
    fases[r["temporada"]].append((int(r["ordem"]), r["fase"]))
n = 0
for t in sorted(fases):
    fs = sorted(fases[t])
    datas = [(o, f, ini[t].get(f, "")) for o, f in fs]
    ruins = [(a, b) for a, b in zip(datas, datas[1:]) if a[2] and b[2] and b[2] < a[2]]
    if ruins:
        n += 1
        print(t, "; ".join(f"{a[0]} {a[1]} ({a[2]}) > {b[0]} {b[1]} ({b[2]})" for a, b in ruins))
print(f"edições com fase fora de ordem: {n}")
