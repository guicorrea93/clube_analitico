"""Placar da ESPN (arquivos da coleta) x placar do pacote, nos jogos casados (fonte_id com espn:<id>). Por década.
Uso: python -I revisao/CCB/espn_x_pacote.py slug [-v]"""
import csv, glob, json, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]; pref = slug.replace("-", "")
E = {}
for f in glob.glob(f"data/coleta/{slug}/espn/*.json"):
    for j in json.load(open(f, encoding="utf-8")): E[j["id"]] = j
tot = Counter(); dif = []
for p in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
    m = re.search(r"espn:(\d+)", p["fonte_id"])
    if not m or m.group(1) not in E: continue
    j = E[m.group(1)]; dec = p["temporada"][:3] + "0s"
    tot[dec] += 1
    pe = (j["gols_mandante"], j["gols_visitante"]); pp = (p["gols_mandante"], p["gols_visitante"])
    inv = j["mandante"] and p["mandante"] and False
    if pe != pp and pe != pp[::-1]:
        tot[dec + " diferente"] += 1; dif.append((p["temporada"], p["data"], p["mandante"], pp, p["visitante"], "ESPN", j["mandante"], pe, j["visitante"], j["situacao"], p["observacao"][:60]))
print(slug, dict(sorted(tot.items())))
if "-v" in sys.argv:
    for d in dif: print("  ", *d, sep=" | ")
