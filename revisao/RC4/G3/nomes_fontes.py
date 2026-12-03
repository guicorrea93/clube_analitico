from comum import *
import unicodedata, collections, re
def norm(s):
    s=s or ""; return "".join(c for c in unicodedata.normalize("NFKD",s) if not unicodedata.combining(c)).lower().replace("-"," ")
def fam(f):
    f=f or ""
    for k in ["ESPN","RSSSF","ogol","BDFutbol","Wikip","transfermarkt"]:
        if k.lower() in f.lower(): return k
    return f[:15]
for S in ["ger-1","fra-1","por-1","ita-1","esp-1"]:
    r=q("""select g.jogador,c.nome,g.fonte,e.temporada from gol g join partida p using(partida_id) join edicao e using(edicao_id) join competicao co using(competicao_id) join clube c on c.clube_id=g.clube_id where slug=?""",S)
    by=collections.defaultdict(lambda: collections.defaultdict(lambda:[0,set(),set()]))
    for j,c,f,t in r:
        x=by[(norm(j),c)][j]; x[0]+=1; x[1].add(fam(f)); x[2].add(t)
    pares=[(k[1],{j:(v[0],sorted(v[1]),min(v[2]),max(v[2])) for j,v in d.items()}) for k,d in by.items() if len(d)>1]
    fontes=collections.Counter()
    for c,d in pares:
        fs=tuple(sorted(set(sum([v[1] for v in d.values()],[]))))
        fontes[fs]+=1
    print(S,len(pares),fontes.most_common(6))
    for c,d in sorted(pares,key=lambda x:-sum(v[0] for v in x[1].values()))[:4]: print("   ",c,d)
