"""IR2: divisao das linhas estaduais/locais/regionais fora do Brasil na CONMEBOL, antes e depois (D-272)."""
import sys
sys.path.insert(0, __file__.rsplit("\\",1)[0] if "\\" in __file__ else __file__.rsplit("/",1)[0])
from carregar import comp, ordem
from collections import Counter
A, B, O = comp("fc675a484"), comp("e7eb66540"), ordem("e7eb66540")
c = Counter(); mud = 0; tot=0
for i, r in B.items():
    if r["pais"] in {"ARG","BOL","PER","ECU","PAR","CHI","COL","URU","VEN"} and r["escopo"] not in ("nacional","internacional") and not r["parte_de"]:
        tot += 1
        a = A.get(i)
        if a and a["divisao"] != r["divisao"]: mud += 1
        grupo = i.split("-")[0] + ":" + r["escopo"] + ":" + ("UFI" if "-liga-" in i and r["pais"]=="PAR" else "")
        key = (r["pais"], r["escopo"], (a or {}).get("divisao","novo"), r["divisao"])
        c[key]+=1
print("linhas", tot, "mudaram divisao", mud)
for k,v in sorted(c.items()): print(k, v)
