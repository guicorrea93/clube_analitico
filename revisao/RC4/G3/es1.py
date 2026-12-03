from comum import *
import collections
S="esp-1"
cr=collections.Counter(x["criterio"] for x in pac(S,"fases")); print("pacote criterios",cr.most_common(5))
print("banco",q("select f.criterio,count(*) from fase f join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? group by 1",S))
def cor_site(t,r):
    e=eds(S,t); nomes=[x[0] for x in e["tab"]]; c=e["cor"]
    return sorted([(c["pos"][k][r-1],nomes[c["cl"][k]],c["pts"][k][r-1]) for k in range(len(c["cl"]))])
print("1928/29 r2 site", cor_site("1928/29",2))
print("1928/29 r2 banco", q("""select r.posicao,c.nome,r.pontos,r.gols_pro-r.gols_contra from classificacao_rodada r join edicao e using(edicao_id) join competicao co using(competicao_id) join clube c using(clube_id) where slug=? and temporada='1928/29' and rodada=2 order by 1""",S))
for t in ["1969/70","1995/96","1954/55","1972/73","1981/82","1963/64"]:
    e=eds(S,t); n=max(len(x) for x in e["cor"]["pos"])
    last=cor_site(t,n); tab=[(x[0],x[1]) for x in tab_site(S,t)]
    print(t,"ultima rodada corrida == classificação:", [(p,c) for p,c,_ in last]==tab)
# rebuild check: count positions in banco classificacao_rodada differing from esp rule? skip; compare with QE list file
