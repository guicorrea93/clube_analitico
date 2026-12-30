import csv,subprocess,io,sys
from collections import defaultdict
def rd(ref,slug,arq):
    t=subprocess.run(["git","show",f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"],capture_output=True).stdout.decode()
    return list(csv.DictReader(io.StringIO(t)))
for slug in ["arg-1","arg-2","arg-3","uru-1","uru-2","uru-3","par-1","par-2","par-3"]:
    out=[]
    R={}
    for ref in ("06582ab0","c91955e24","95cd0159e"):
        d=defaultdict(set)
        for r in rd(ref,slug,"classificacao_final"):
            if "rebaix" in r["situacao"]: d[r["temporada"]].add(r["clube"])
        R[ref]=d
    for t in sorted(set().union(*[set(v) for v in R.values()])):
        a,b,c=R["06582ab0"][t],R["c91955e24"][t],R["95cd0159e"][t]
        if a!=c or b!=c:
            out.append(f"  {t}: 0658 só {sorted(a-c)} | atual só {sorted(c-a)} | c919->atual +{sorted(c-b)} -{sorted(b-c)}")
    print(slug,len(out)); print("\n".join(out))
