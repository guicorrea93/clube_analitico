import csv,subprocess,io,sys
from collections import Counter,defaultdict
def rd(ref,slug,arq):
    t=subprocess.run(["git","show",f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"],capture_output=True).stdout.decode()
    return list(csv.DictReader(io.StringIO(t)))
for slug in sys.argv[1:]:
    P=rd("95cd0159e",slug,"partidas"); C=rd("95cd0159e",slug,"classificacao_final")
    tot=defaultdict(Counter); des=defaultdict(Counter)
    for p in P:
        for c in (p["mandante"],p["visitante"]):
            if p["fase"].startswith("Desempate"): des[p["temporada"]][c]+=1
            else: tot[p["temporada"]][c]+=1
    n=0; ex=[]
    for r in C:
        t,c=r["temporada"],r["clube"]
        if des[t][c] and r["jogos"] and int(r["jogos"])==tot[t][c]+des[t][c] and des[t][c]>0:
            n+=1; ex.append(f"{t} {c} {r['jogos']} (sem desempate {tot[t][c]})")
    print(slug,"linhas que contam Desempate:",n,"; ".join(ex))
