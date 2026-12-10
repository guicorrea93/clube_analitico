"""RC5/CC1 - jogos do pacote atual x calendário do transfermarkt (cache CCA), com o casamento de nomes do tm_comparar.py.
uso: python -I revisao/RC5/CC1/tm_pacote.py <slug> <temporada> <arquivo_tm>...   Só leitura."""
import sys, csv, datetime
sys.stdout.reconfigure(encoding="utf-8")
src = open("revisao/CCA/tm_comparar.py", encoding="utf-8").read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "tm", "exec"), ns)
slug, temp, arqs = sys.argv[1], sys.argv[2], sys.argv[3:]
jogos = [(p["data"], p["mandante"], p["visitante"], int(p["gols_mandante"] or -1), int(p["gols_visitante"] or -1), p["fase"])
         for p in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")) if p["temporada"] == temp]
clubes = sorted({j[1] for j in jogos} | {j[2] for j in jogos})
MAN = {"D.C. United": "DC United", "MetroStars": "New York Red Bulls", "Kansas City Wizards": "Sporting Kansas City",
       "Dallas Burn": "FC Dallas", "San Jose Clash": "San Jose Earthquakes"}
def casa(nome):
    if nome in MAN and MAN[nome] in clubes: return MAN[nome]
    n = ns["norm"](nome)
    best = max(clubes, key=lambda c: (len(n & ns["norm"](c)), -len(ns["norm"](c) ^ n)))
    return best if n & ns["norm"](best) else None
tm = ns["tm_jogos"](arqs)
usados = set(); exata = um = 0; dif = []; sem = []
for g in tm:
    m, v = casa(g["m"]), casa(g["v"])
    c = [(i, j) for i, j in enumerate(jogos) if i not in usados and j[1] == m and j[2] == v]
    if not c or not g["data"]:
        sem.append(g); continue
    def dd(j):
        try: return abs((datetime.date.fromisoformat(j[0]) - datetime.date.fromisoformat(g["data"])).days)
        except Exception: return 999
    i, j = min(c, key=lambda x: dd(x[1])); usados.add(i)
    d = dd(j)
    if d == 0: exata += 1
    elif d == 1: um += 1
    else: dif.append((g["data"], j[0], m, v, j[5]))
print(f"{slug} {temp}: TM {len(tm)}; data igual {exata}; ±1 {um}; diferente {len(dif)}; sem par {len(sem)}")
for x in dif: print("   dif", x)
for g in sem[:5]: print("   sem par", g)
