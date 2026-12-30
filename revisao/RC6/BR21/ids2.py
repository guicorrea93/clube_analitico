"""BR21: tipo da mudança de cada partida_id (clubes / data / placar), f0a64d701 x 6121ddd97, sem renomes."""
import csv, io, subprocess, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
L = sys.argv[1:]
def show(c, s):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/partidas.csv"], capture_output=True)
    return {p["id"]: p for p in csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))}
REN = {"Atl. Três Corações": "Atlético Três Corações", "Nacional Atl. Muriaé": "Nacional de Muriaé", "13 De Maio": "13 de Maio",
       "Dom Pedro": "Real Brasília", "Paraíso": "Intercap", "Toledo": "Toledo FC", "Maringá": "Maringá FC 1995"}
for s in L:
    a, b = show("6121ddd97", s), show("f0a64d701", s)
    t = defaultdict(Counter); ex = defaultdict(list)
    for i in sorted(set(a) & set(b)):
        x, y = a[i], b[i]
        cx = {REN.get(x["mandante"], x["mandante"]), REN.get(x["visitante"], x["visitante"])}; cy = {y["mandante"], y["visitante"]}
        tipos = []
        if cx != cy: tipos.append("clubes")
        if x["data"] != y["data"]: tipos.append("data")
        if (x["gols_mandante"], x["gols_visitante"], x["resultado_especial"]) != (y["gols_mandante"], y["gols_visitante"], y["resultado_especial"]) and cx == cy: tipos.append("placar")
        if tipos:
            k = "+".join(tipos); t[i[:4]][k] += 1
            if len(ex[(i[:4], k)]) < 2: ex[(i[:4], k)].append(f"{i} {x['data']} {x['mandante']} {x['gols_mandante']}-{x['gols_visitante']} {x['visitante']} => {y['data']} {y['mandante']} {y['gols_mandante']}-{y['gols_visitante']} {y['visitante']} {y['resultado_especial']}")
    print("##", s)
    for ano in sorted(t):
        print(" ", ano, dict(t[ano]))
        for k in t[ano]:
            if k != "clubes+data" : [print("     ", e) for e in ex[(ano, k)]]
