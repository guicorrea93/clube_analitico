# -*- coding: utf-8 -*-
"""RC6/AS29 (cópia do AS21): grafias do mesmo jogador no mesmo clube e temporada (só apóstrofo, hífen, espaço, maiúscula, acento)
no gols.csv do commit. Uso: python revisao/RC6/AS29/grafias.py <slug> <commit>. Só leitura."""
import csv, io, re, subprocess, sys, unicodedata
from collections import Counter, defaultdict
slug, c = sys.argv[1:3]
def ler(a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
tp = {p["id"]: p["temporada"] for p in ler("partidas")}
g = defaultdict(Counter)
for x in ler("gols"):
    if not x["jogador"]: continue
    k = unicodedata.normalize("NFKD", x["jogador"]).encode("ascii", "ignore").decode().lower()
    k = re.sub(r"[\s'`´\-\.]", "", k)
    g[(tp.get(x["partida_id"]), x["clube"], k)][x["jogador"]] += 1
n = 0
for k, v in sorted(g.items(), key=lambda z: str(z[0])):
    if len(v) > 1:
        n += 1; print(k[0], "|", k[1], "|", dict(v))
print("grupos:", n)
