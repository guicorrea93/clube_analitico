import sys, collections, re
from pac import ler
slug=sys.argv[1]
P=ler(slug,"partidas"); E={e["temporada"]:e for e in ler(slug,"edicoes")}; Cl=ler(slug,"clubes")
print("contra si:",[p["id"] for p in P if p["mandante"]==p["visitante"]])
d=collections.Counter((p["temporada"],p["data"],frozenset((p["mandante"],p["visitante"]))) for p in P if p["data"])
print("repetido:",[k for k,v in d.items() if v>1])
c=collections.Counter()
for p in P:
    if p["data"]:
        c[(p["data"],p["mandante"])]+=1; c[(p["data"],p["visitante"])]+=1
print("2 jogos no dia:",[k for k,v in c.items() if v>1])
print("vice sem campeão:",[t for t,e in E.items() if e["vice"] and not e["campeao"]])
fora=[]
for p in P:
    if not p["data"]: continue
    e=E[p["temporada"]]; a=int(p["data"][:4])
    if a<int(e["ano_inicio"]) or a>int(e["ano_fim"])+ (0 if e["ano_inicio"]==e["ano_fim"] else 0): fora.append((p["temporada"],p["data"],p["mandante"],p["visitante"]))
print("fora da janela:",fora[:10],len(fora))
print("0000:",[p["id"] for p in P if p["data"].startswith("0000")])
nomes={p["mandante"] for p in P}|{p["visitante"] for p in P}|{x["clube"] for x in Cl}
print("nomes estranhos:",[n for n in nomes if re.fullmatch(r"[\d\s]+",n) or "�" in n or "Ã" in n])
