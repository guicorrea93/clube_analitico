from comum import *
import csv, re, collections
S="ita-1"
# IT-008 datas
rows=list(csv.DictReader(open(RAIZ/"revisao/IT/datas_corrigir.csv",encoding="utf-8")))
pk={(x["temporada"],x["mandante"],x["visitante"]):x["data"] for x in pac(S,"partidas")}
bk={}
for t,d,m,v in q("""select e.temporada,p.data,m.nome,v.nome from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
   join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id where co.slug=?""",S):
    bk[(t,m,v)]=d
okp=okb=0; ruins=[]
for x in rows:
    k=(x["temporada"],x["mandante"],x["visitante"])
    okp+= pk.get(k)==x["data_certa"]; okb+= bk.get(k)==x["data_certa"]
    if bk.get(k)!=x["data_certa"]: ruins.append((k,pk.get(k),bk.get(k),x["data_certa"]))
print("IT-008",len(rows),"pacote ok",okp,"banco ok",okb, ruins[:5])
# IT-009
for t,a,b in [("1945/46","Napoli","Siena"),("1945/46","Siena","Napoli"),("1945/46","Roma","Palermo FC"),("1945/46","Palermo FC","Roma"),("2001/02","Brescia","Lecce")]:
    print("IT-009",t,a,b,"P",pk.get((t,a,b)),"B",bk.get((t,a,b)))
# clubes com 2 jogos no mesmo dia, serie A (excluindo era antiga sem data)
dd=collections.Counter()
for (t,m,v),d in bk.items():
    if d: dd[(d,m)]+=1; dd[(d,v)]+=1
rep=[k for k,n in dd.items() if n>1]
print("2 jogos no mesmo dia (banco):",len(rep),rep[:10])
# IT-010
awd={}
for t,d,m,v,re_ in q("""select e.temporada,p.data,m.nome,v.nome,p.resultado_especial from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
   join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id where co.slug=?""",S):
    awd[(t,d,m,v)]=re_
pa={(x["temporada"],x["data"],x["mandante"],x["visitante"]):x["resultado_especial"] for x in pac(S,"partidas")}
n=okp=okb=0; falta=[]
for l in open(RAIZ/"revisao/IT/tavolino_sem_awd.txt",encoding="utf-8"):
    m_=re.match(r"(\S+) (\S+) (.+?) x (.+?): ",l)
    if not m_: continue
    t,d,a,b=m_.groups(); n+=1
    # data pode ter mudado; procurar por temporada+clubes
    pb=[v for (tt,dd_,mm,vv),v in awd.items() if tt==t and mm==a and vv==b]
    pp=[v for (tt,dd_,mm,vv),v in pa.items() if tt==t and mm==a and vv==b]
    okb+= pb==["awd"]; okp+= pp==["awd"]
    if pb!=["awd"]: falta.append((t,a,b,pp,pb))
print("IT-010",n,"pacote awd",okp,"banco awd",okb,falta)
print([k for k in rep if k[0]>="1929-09"])
