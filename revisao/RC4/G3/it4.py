from comum import *
import collections
S="ita-1"
print("== IT-012")
for t,cs in [("1942/43",["Bari","Sampierdarenese","Liguria"]),("1954/55",["SPAL","Pro Patria"]),("2005/06",["Messina"])]:
    for x in cf_db(S,t):
        if x[1] in cs: print(" B",t,x[0],x[1],x[10],"|",x[11])
    for x in cf_pac(S,t):
        if x["clube"] in cs: print(" P",t,x["posicao"],x["clube"],x["situacao"],"|",x["observacao"])
print("== IT-013 2005/06")
for x in cf_db(S,"2005/06"):
    if x[9] or x[1] in ("Juventus","Milan","Fiorentina","Lazio","Inter de Milão"): print(" B",x[0],x[1],x[8],x[9],x[10],"|",x[11])
print(" ED",ed(S,"2005/06"), "| ED 2004/05", ed(S,"2004/05"))
for x in tab_site(S,"2005/06"):
    if x[9] or x[1] in ("Juventus",): print(" S",x)
print(ed_db(S,"2005/06"))
print("== IT-014")
for t in ["1982/83","1986/87","1987/88","1988/89","1989/90","1991/92","1993/94"]:
    b=[(x[0],x[1],x[8]) for x in cf_db(S,t)]
    s=[(x[0],x[1],x[8]) for x in tab_site(S,t)]
    fonte=set(x["fonte"] for x in cf_pac(S,t))
    print(t,"banco==site",b==s,fonte)
print([ (x[0],x[1],x[8]) for x in cf_db(S,"1988/89")][8:16])
print("== IT-015", site(S)["EDS"][-1]["id"], site(S)["ED"][-1])
print("== IT-017 títulos site")
c=collections.Counter(e["campeao"] for e in site(S)["ED"])
print(c.most_common(10))
print([ (e["id"]) for e in site(S)["EDS"][:32]])
print("== IT-018 desempates")
r=q("""select e.temporada,f.nome,m.nome,v.nome,p.gols_mandante,p.gols_visitante from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f on f.fase_id=p.fase_id
 join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id where co.slug=? and f.nome like 'Desempate%'""",S)
print(len(r), sorted(set(x[0] for x in r)))
print(len([x for x in pac(S,"partidas") if x["fase"].startswith("Desempate")]))
n=sum(len(e.get("xj",[])) for e in site(S)["EDS"]); print("site xj",n)
print([x for x in r if x[0]=="1963/64"])
