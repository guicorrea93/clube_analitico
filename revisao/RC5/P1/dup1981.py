import json, subprocess, sys
from util import RAIZ
def carrega(rev):
    t = subprocess.run(["git", "-C", RAIZ, "show", rev + ":painel/dados/bra-serie-b.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=")+1:].strip().rstrip(";"))
for rev in sys.argv[1:]:
    d = carrega(rev)
    for e in d["EDS"]:
        if e["ano"] == 1981:
            t = e["tab"]; gE = e["grupos"]
            L = [(t[m][0], t[v][0], gm, gv, sg) for g, m, v, gm, gv, sg, *r in e["jogos"] if sg == "Grupo E" or "Comercial-MS" in (t[m][0], t[v][0])]
            print(rev, "j", e["j"], "GrupoE", sum(1 for x in L if x[4] == "Grupo E"), [x for x in L if x[0] == "América-RJ" and "Comercial" in x[1]], [r for r in t if r[0]=="Comercial-MS"])
