# AR-001..AR-016, QU-001: pódio e tabelas (pacote, banco, site)
from base import *
S='arg-1'; d=site(S)
cls={}
for r in pacote(S,'classificacao_final'): cls.setdefault(r['temporada'],[]).append(r)
ped={r['temporada']:r for r in pacote(S,'edicoes')}
P=pacote(S,'partidas')
def tab(t,n=8,clubes=None):
    p=cls[t]; e=ed_db(S,t); ed,es=site_ed(d,t)
    print('##',t,'| PAC camp/vice',ped[t]['campeao'],'/',ped[t]['vice'],'| DB',e[1:3],'| SITE',ed['campeao'],'/',ed['vice'],'/',ed['terceiro'],'| jogos pac',sum(1 for x in P if x['temporada']==t),'db',len(jogos_db(S,t)),'site j',es['j'],len(es['jogos']))
    dbt={x[1]:x for x in cls_db(S,t)}; st={x[0]:x for x in es['tab']}
    for r in p:
        if (clubes and r['clube'] in clubes) or (not clubes and int(r['posicao'])<=n):
            x=dbt.get(r['clube']); s=st.get(r['clube'])
            print('   ',r['posicao'],r['clube'][:24],r['jogos'],r['vitorias'],r['empates'],r['derrotas'],r['gols_pro']+'-'+r['gols_contra'],r['pontos'],'aj',r['ajuste_pontos'],r['situacao'],'|DB',x[0] if x else None,x[8] if x else None,'|SITE',s[1:] if s else None, '|',r['fonte'][:30],r['observacao'][:60])
    print('    n clubes pac',len(p),'db',len(dbt),'site',len(st))
tab('1913 Federación',4)
tab('1976 Nacional',3)
tab('1987/88',3,{'San Lorenzo','Racing Club','Instituto','Racing de Córdoba','Unión'})
tab('1989/90',5,{'Independiente','Boca Juniors','Rosario Central',"Newell's Old Boys",'Talleres'})
tab('2008/09 Apertura',13)
tab('1926 Amateurs',5)
tab('1926 Asociación',5)
tab('1919 Asociación',7)
tab('1919 Amateurs',6)
tab('1912 Asociación',12)
tab('1895',4)
tab('1896',6)
tab('1997/98 Apertura',6,{'Rosario Central','San Lorenzo','River Plate','Huracán'})
tab('1974 Nacional',3); tab('1929',3)
tab('1949',3,{'Boca Juniors','Tigre','Huracán','Lanús','Gimnasia La Plata','Estudiantes'})
