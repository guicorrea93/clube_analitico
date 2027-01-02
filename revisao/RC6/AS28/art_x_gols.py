# -*- coding: utf-8 -*-
"""RC6/AS28: cada artilheiro do artilheiros.csv contra os gols do mesmo nome (e clube) no gols.csv do commit. Só leitura."""
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
slug, c = sys.argv[1:3]
def ler(a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
tp = {p["id"]: p["temporada"] for p in ler("partidas")}
g = Counter(); gt = Counter()
for x in ler("gols"):
    if x["tipo"] != "contra":
        g[(tp.get(x["partida_id"]), x["jogador"], x["clube"])] += 1
    gt[tp.get(x["partida_id"])] += 1
print("==", slug, c)
for a in ler("artilheiros"):
    n = g[(a["temporada"], a["jogador"], a["clube"])]
    if gt[a["temporada"]] and str(n) != a["gols"]:
        print(f"  {a['temporada']} {a['jogador']} ({a['clube']}) artilheiros {a['gols']} x gols.csv {n} | {a['fonte'][:70]}")
