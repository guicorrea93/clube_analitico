"""RC5/CC1 - USA1-004: MLS 1996, mando do pacote atual x transfermarkt (cache CCA). Só leitura."""
import sys, csv, datetime
sys.stdout.reconfigure(encoding="utf-8")
src = open("revisao/CCA/tm_comparar.py", encoding="utf-8").read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "tm", "exec"), ns)
tm = ns["tm_jogos"](["data/cache/revisao/CCA/tmus_mls_1995.html"])
M = {"D.C. United": "DC United", "New York/New Jersey Metrostars": "New York Red Bulls", "Kansas City Wiz": "Sporting Kansas City",
     "Dallas Burn": "FC Dallas", "San Jose Clash": "San Jose Earthquakes", "Tampa Bay Mutiny (1994 - 2002)": "Tampa Bay Mutiny"}
jogos = [(p["data"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"], p["fase"]) for p in
         csv.DictReader(open("data/coleta/usa-1/pacote/partidas.csv", encoding="utf-8")) if p["temporada"] == "1996"]
mesmo = inv = nada = 0
ex = []
for g in tm:
    m, v = M.get(g["m"], g["m"]), M.get(g["v"], g["v"])
    d = datetime.date.fromisoformat(g["data"])
    perto = [j for j in jogos if j[0] and abs((datetime.date.fromisoformat(j[0]) - d).days) <= 1]
    if any(j[1] == m and j[2] == v for j in perto): mesmo += 1
    elif any(j[1] == v and j[2] == m for j in perto):
        inv += 1; ex.append((g["data"], g["m"], g["res"], g["v"]))
    else:
        nada += 1; ex.append(("sem par", g["data"], g["m"], g["res"], g["v"]))
print(f"MLS 1996 (pacote atual): TM {len(tm)} jogos; mesmo mando {mesmo}; invertido {inv}; sem par {nada}")
for x in ex[:10]: print("  ", x)
from collections import Counter
print("fases 1996:", Counter(j[5] for j in jogos))
