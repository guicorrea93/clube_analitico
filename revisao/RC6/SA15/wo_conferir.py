import csv,subprocess,io,re,sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
def rd(ref,slug,arq):
    t=subprocess.run(["git","show",f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"],capture_output=True).stdout.decode()
    return list(csv.DictReader(io.StringIO(t)))
tot=Counter(); sus=[]
for slug in ["arg-1","arg-2","arg-3","uru-1","uru-2","uru-3","par-1","par-2","par-3"]:
    A={p["id"]:p for p in rd("95cd0159e",slug,"partidas")}
    B={p["id"]:p for p in rd("c91955e24",slug,"partidas")}
    for i,p in A.items():
        q=B.get(i)
        if q and p["resultado_especial"]=="wo" and q["resultado_especial"]!="wo":
            tot[slug]+=1
            o=p["observacao"]
            m=re.match(r"pontos para o (.+?) \(decisão",o)
            w=m.group(1) if m else None
            ok = w in (p["mandante"],p["visitante"])
            print(f"{'OK ' if ok else '?? '}{slug} {i} {p['mandante']} x {p['visitante']} | era {q['gols_mandante']}-{q['gols_visitante']} {q['resultado_especial']} | {o[:260]}")
print(tot,sum(tot.values()))
