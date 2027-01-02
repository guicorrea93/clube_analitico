# -*- coding: utf-8 -*-
"""RC6/AS29: clube com 2 jogos na mesma temporada+fase+grupo+rodada (só linhas com rodada), no commit; marca os ids novos.
Uso: python revisao/RC6/AS29/rodada_dupla.py <slug> <base> <commit>"""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug, base, c = sys.argv[1:4]
def ler(r):
    p = subprocess.run(["git", "show", f"{r}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(p.stdout.decode("utf-8"))))
ids_b = {p["id"] for p in ler(base)}
d = defaultdict(list)
for p in ler(c):
    if not p["rodada"]: continue
    for cl in (p["mandante"], p["visitante"]):
        d[(p["temporada"], p["fase"], p["grupo"], p["rodada"], cl)].append(p["id"])
for k, v in sorted(d.items()):
    if len(v) > 1 and any(i not in ids_b for i in v):
        print(k, v, "(novo:", [i for i in v if i not in ids_b], ")")
