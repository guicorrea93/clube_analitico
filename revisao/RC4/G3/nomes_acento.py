from comum import *
import unicodedata, collections
def norm(s):
    s=s or ""
    return "".join(c for c in unicodedata.normalize("NFKD",s) if not unicodedata.combining(c)).lower().replace("-"," ")
for S in ["eng-1","esp-1","ita-1","ger-1","fra-1","por-1"]:
    r=q("""select g.jogador,c.nome,count(*) from gol g join partida p using(partida_id) join edicao e using(edicao_id) join competicao co using(competicao_id) join clube c on c.clube_id=g.clube_id where slug=? group by 1,2""",S)
    by=collections.defaultdict(list)
    for j,c,n in r: by[(norm(j),c)].append((j,n))
    pares=[(k[1],v) for k,v in by.items() if len(v)>1]
    pares.sort(key=lambda x:-sum(n for _,n in x[1]))
    print(S,len(pares),pares[:8])
