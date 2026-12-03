from comum import *
import collections, re
S="por-1"
bk={}
for t,d,m,v in q("""select e.temporada,p.data,m.nome,v.nome from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
   join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id where co.slug=?""",S):
    bk[(t,m,v)]=d
for k in [("1979/80","Marítimo","Portimonense"),("1993/94","Sporting","Famalicão"),("1997/98","Leça","Boavista"),("1938/39","Belenenses","Sporting"),("1939/40","Académico do Porto","Sporting"),("1939/40","Porto","Académico do Porto")]:
    print("PT-010",k,bk.get(k))
dd=collections.Counter()
for (t,m,v),d in bk.items():
    if d: dd[(d,m)]+=1; dd[(d,v)]+=1
print(" 2 jogos mesmo dia:",[k for k,n in dd.items() if n>1])
print(open(RAIZ/"data/coleta/por-1/correcoes/datas.csv",encoding="utf-8").read()[:300] if (RAIZ/"data/coleta/por-1/correcoes/datas.csv").exists() else "sem datas.csv")
A=lambda t: q("select a.jogador,a.gols from artilheiro a join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? and temporada=?",S,t)
print("PT-012",A("2018/19"),eds(S,"2018/19")["artof"]); print("PT-013",A("2025/26"),eds(S,"2025/26")["artof"])
for t,c in [("1950/51","Vitória de Setúbal"),("1961/62","Beira-Mar"),("1973/74","Beira-Mar"),("1997/98","Leça"),("2005/06","Gil Vicente"),("2008/09","Estrela da Amadora"),("2019/20","Vitória de Setúbal"),("2023/24","Estrela da Amadora"),("1946/47","SL Elvas")]:
    print("PT-016/17/18",t,c,[(x[0],x[10],x[11]) for x in cf_db(S,t) if x[1]==c])
print(q("select nome,observacao from clube where nome like '%Estrela%' or nome like '%Elvas%'"))
r=q("""select e.ano_inicio,p.gols_mandante+p.gols_visitante,(select count(*) from gol g where g.partida_id=p.partida_id) from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? and e.ano_inicio between 1999 and 2010 and p.gols_mandante+p.gols_visitante>0""",S)
c=collections.defaultdict(lambda:[0,0,0,0])
for a,g,n in r: x=c[a]; x[0]+=1; x[1]+= n==0; x[2]+=g; x[3]+=n
print("PT-019",{a:tuple(v) for a,v in sorted(c.items())})
r=q("select count(*), sum(arbitro is not null and arbitro<>'') from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=?",S); print("PT-020",r)
