"""IR2: mostra linhas (competicoes e ordem) no fc675a484 e no e7eb66540 por id ou trecho de id/nome."""
import sys
sys.path.insert(0, __file__.rsplit("\\",1)[0] if "\\" in __file__ else __file__.rsplit("/",1)[0])
from carregar import comp, ordem
A, B, OB = comp("fc675a484"), comp("e7eb66540"), ordem("e7eb66540")
for q in sys.argv[1:]:
    for i in sorted(set(A)|set(B)):
        a, b = A.get(i), B.get(i)
        r = b or a
        if q in i or q.lower() in r["nome"].lower():
            print("==", i, "(sumiu)" if not b else "", "(novo)" if not a else "")
            if b:
                print("   B:", {k:v for k,v in b.items() if k not in ("id",)})
                if a:
                    d = {k:(a[k],b[k]) for k in a if a[k]!=b.get(k)}
                    if d: print("   mudou:", d)
            else:
                print("   A:", a)
            o = OB.get(i)
            if o: print("   ORDEM:", {k:o[k] for k in ("pos_conf","camada","nome_camada","marca","divisao","coleta","slug","inicio","fim","situacao")})
