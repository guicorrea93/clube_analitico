"""IR2: D-272 - divisao x texto da observação (Nº nível) nas linhas estaduais/locais fora do Brasil; amostra de 30."""
import os, re, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carregar import comp
B = comp("e7eb66540")
P = {"ARG","BOL","PER","ECU","PAR"}
linhas = [r for r in B.values() if r["pais"] in P and r["escopo"] in ("estadual","local") and not r["parte_de"] and r["divisao"]]
conflito = []
for r in linhas:
    m = re.findall(r"(\d)º nível", r["observacao"])
    if m and r["divisao"] not in m: conflito.append((r["id"], r["divisao"], m))
print("linhas", len(linhas), "conflito texto x divisao", len(conflito))
for c in conflito[:30]: print("  ", c)
random.seed(30122026)
grupos = {}
for r in linhas: grupos.setdefault((r["pais"], r["escopo"]), []).append(r)
quota = {("ARG","local"):6, ("ARG","estadual"):2, ("PAR","local"):6, ("PER","estadual"):6, ("ECU","estadual"):5, ("BOL","estadual"):5}
for g, n in quota.items():
    for r in random.sample(grupos[g], min(n, len(grupos[g]))):
        print(g, r["id"], "div", r["divisao"], "|", r["fonte"][:80], "|", r["observacao"][:160])
