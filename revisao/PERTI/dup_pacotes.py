"""Jogos das copas da letra b que aparecem (mesma data, mesmo par) nos PACOTES das ligas do mesmo país (inclusive os que ainda não estão no banco)."""
import csv, sys, glob, os
sys.stdout.reconfigure(encoding="utf-8")
copas = sys.argv[1:]
for s in copas:
    pais = s.split("-")[0]
    mine = {(j["data"], frozenset((j["mandante"], j["visitante"]))): j for j in csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")) if j["data"]}
    n = 0
    for p in sorted(glob.glob(f"data/coleta/{pais}-*/pacote/partidas.csv")):
        o = p.replace("\\", "/").split("/")[2]
        if o == s: continue
        for j in csv.DictReader(open(p, encoding="utf-8")):
            k = (j["data"], frozenset((j["mandante"], j["visitante"])))
            if k in mine: n += 1; print(f"  {s} {mine[k]['id']} == {o} {j['temporada']} {j['fase']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}")
    print(s, "repetidos em outros pacotes do país:", n)
