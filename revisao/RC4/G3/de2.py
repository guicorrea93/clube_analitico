from comum import *
import csv, collections
S="ger-1"
rows=list(csv.DictReader(open(RAIZ/"revisao/DE/datas_corrigir.csv",encoding="utf-8")))
print(rows[0].keys())
bk={}
for t,d,m,v,re_,obs in q("""select e.temporada,p.data,m.nome,v.nome,p.resultado_especial,p.observacao from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
   join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id where co.slug=?""",S):
    bk[(t,m,v)]=(d,re_,obs)
pk={(x["temporada"],x["mandante"],x["visitante"]):x["data"] for x in pac(S,"partidas")}
ok=okp=0; ruim=[]; duv=[]
for x in rows:
    k=(x["temporada"],x["mandante"],x["visitante"])
    if x["veredito"].startswith("corrigir"):
        okb= bk.get(k,(None,))[0]==x["data_transfermarkt"]; ok+=okb; okp+= pk.get(k)==x["data_transfermarkt"]
        if not okb: ruim.append((k,bk.get(k,(None,))[0],x["data_transfermarkt"]))
    else: duv.append((k,x["veredito"][:30],pk.get(k),bk.get(k,(None,))[0],x["data_transfermarkt"]))
print("DE-003 corrigir:",sum(1 for x in rows if x["veredito"].startswith("corrigir")),"banco ok",ok,"pacote ok",okp,ruim[:5])
print("DE-004",duv)
print("Schalke x Düsseldorf 1980/81", bk.get(("1980/81","Schalke 04","Fortuna Düsseldorf")))
dd=collections.Counter()
for (t,m,v),(d,_,_) in bk.items():
    if d and t>="1963": dd[(d,m)]+=1; dd[(d,v)]+=1
print("2 jogos mesmo dia desde 1963:",[k for k,n in dd.items() if n>1][:10])
print("DE-005")
for t,a,b in [("1970/71","Borussia Mönchengladbach","Werder Bremen"),("1976/77","Kaiserslautern","Fortuna Düsseldorf"),("1992/93","Bayer Uerdingen","Eintracht Frankfurt"),("1994/95","Eintracht Frankfurt","Bayern de Munique"),("2010/11","St. Pauli","Schalke 04")]:
    j=[x for x in jogos_db(S,t) if x[1]==a and x[2]==b]
    print(" ",t,a,b,[(x[3],x[4],x[5],x[6]) for x in j], [ (x["resultado_especial"],x["observacao"][:40]) for x in jogos_pac(S,t,a,b) if x["mandante"]==a])
