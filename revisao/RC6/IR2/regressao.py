"""IR2: regressão fc675a484 -> e7eb66540 na CONMEBOL (linhas mudadas, sumidas, novas)."""
import sys
sys.path.insert(0, __file__.rsplit("\\",1)[0] if "\\" in __file__ else __file__.rsplit("/",1)[0])
from carregar import comp, CONMEBOL
A, B = comp("fc675a484"), comp("e7eb66540")
campos = ["pais","escopo","uf","nome","divisao","tipo","inicio","fim","situacao","observacao","fonte","slug","parte_de","relacao"]
def conm(r): return r["pais"] in CONMEBOL
sumiu = [i for i in A if i not in B and conm(A[i])]
novo = [i for i in B if i not in A and conm(B[i])]
mud = [i for i in A if i in B and (conm(A[i]) or conm(B[i])) and any(A[i][c]!=B[i][c] for c in campos)]
print("sumiu", len(sumiu)); [print("  -", i, "|", A[i]["nome"], A[i]["inicio"], A[i]["fim"], A[i]["slug"]) for i in sumiu]
print("novo", len(novo)); [print("  +", i, "|", B[i]["nome"], B[i]["divisao"], B[i]["inicio"], B[i]["fim"], "slug=",B[i]["slug"], "pd=",B[i]["parte_de"], "|", B[i]["relacao"]) for i in novo]
from collections import Counter
cc = Counter()
for i in mud:
    for c in campos:
        if A[i][c]!=B[i][c]: cc[c]+=1
print("mudou", len(mud), dict(cc))
modo = sys.argv[1] if len(sys.argv)>1 else ""
if modo:
    for i in mud:
        d = [c for c in campos if A[i][c]!=B[i][c]]
        if modo=="all" or modo in d:
            print("~", i, {c:(A[i][c],B[i][c]) for c in d if c!="observacao"}, "OBS" if "observacao" in d else "")
