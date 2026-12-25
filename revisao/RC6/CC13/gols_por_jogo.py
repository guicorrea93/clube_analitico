"""Gols com autor: base 78959d9d x atual, com o jogo identificado por temporada+data+clubes (nunca pelo partida_id)."""
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
LIGAS = ["aru-1", "sxm-1", "smn-1", "tca-1", "vir-1", "bah-1", "vgb-1", "aia-1", "msr-1", "bon-1"]
REN = {"Pan Am": "Pan Am (Aruba)", "Riverplate": "Riverplate (Aruba)", "Sportboys": "Sportboys (Aruba)",
       "Hot Spurs": "Hot Spurs (Sint Maarten)", "Panam": "Panam (Saint-Martin)"}
def b(s, a):
    r = subprocess.run(["git", "show", f"78959d9d:data/coleta/{s}/pacote/{a}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
def c(s, a):
    return list(csv.DictReader(open(f"data/coleta/{s}/pacote/{a}", encoding="utf-8")))
def chaves(ps, gs):
    j = {p["id"]: (p["temporada"], p["data"], REN.get(p["mandante"], p["mandante"]), REN.get(p["visitante"], p["visitante"])) for p in ps}
    return Counter((j.get(g["partida_id"]), REN.get(g["clube"], g["clube"]), g["jogador"], g["minuto"], g["tipo"]) for g in gs)
for s in LIGAS:
    kb, ka = chaves(b(s, "partidas.csv"), b(s, "gols.csv")), chaves(c(s, "partidas.csv"), c(s, "gols.csv"))
    print("==", s, "saíram", sum((kb - ka).values()), "entraram", sum((ka - kb).values()))
    for k in sorted(kb - ka, key=str): print("  -", k)
    for k in sorted(ka - kb, key=str): print("  +", k)
