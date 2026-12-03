from comum import *
import collections
S="ger-1"
print("DE-001", [ (x[0],x[1],x[8],x[9],x[10],x[11]) for x in cf_db(S,"1971/72") if x[1]=="Arminia Bielefeld"], [x for x in tab_site(S,"1971/72") if x[1]=="Arminia Bielefeld"])
print("  pac", [(x["pontos"],x["ajuste_pontos"]) for x in cf_pac(S,"1971/72") if x["clube"]=="Arminia Bielefeld"])
cr=collections.Counter((x["temporada"][:4]>="1969", x["criterio"]) for x in pac(S,"fases") if int(x["temporada"][:4])>=1963)
print("DE-002 pacote", cr)
print("  banco", q("select e.ano_inicio>=1969,f.criterio,count(*) from fase f join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? and e.ano_inicio>=1963 group by 1,2",S))
def cor_site(t,r):
    e=eds(S,t); nomes=[x[0] for x in e["tab"]]; c=e["cor"]
    return sorted([(c["pos"][k][r-1],nomes[c["cl"][k]],c["pts"][k][r-1]) for k in range(len(c["cl"]))])
print("  1999/00 r1 site", [x for x in cor_site("1999/00",1) if x[1]=="Eintracht Frankfurt"])
print("  1999/00 r1 banco", q("""select r.posicao,c.nome,r.pontos,r.gols_pro,r.gols_contra from classificacao_rodada r join edicao e using(edicao_id) join competicao co using(competicao_id) join clube c using(clube_id) where slug=? and temporada='1999/00' and rodada=1 and c.nome='Eintracht Frankfurt'""",S))
