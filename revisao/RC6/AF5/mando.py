import sys, collections
from pac import ler, BASE
slug=sys.argv[1]
p0=ler(slug,"partidas",BASE[slug]); p1=ler(slug,"partidas")
def k(p): return (p["temporada"],p["fase"],frozenset(((p["mandante"],p["gols_mandante"]),(p["visitante"],p["gols_visitante"]))),p["resultado_especial"])
m0=collections.defaultdict(list)
for p in p0: m0[k(p)].append(p)
for p in p1:
    l=m0.get(k(p))
    if not l: continue
    q=next((x for x in l if x["mandante"]==p["mandante"]), l[0])
    l.remove(q)
    if q["mandante"]!=p["mandante"]:
        print(p["temporada"],p["fase"],"r"+p["rodada"],p["data"] or "(sem)",f'{q["mandante"]} {q["gols_mandante"]}-{q["gols_visitante"]} {q["visitante"]} -> {p["mandante"]} {p["gols_mandante"]}-{p["gols_visitante"]} {p["visitante"]}',"|",p["observacao"][-120:])
