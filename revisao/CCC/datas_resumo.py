import sqlite3
from collections import Counter
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
q='''select co.slug,e.temporada,e.ano_inicio,e.ano_fim,p.data from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
where co.slug in ('jam-1','cuw-1','hai-1','tri-1','sur-1') and p.data>'' order by co.slug,e.ano_inicio,e.edicao_id,p.data'''
d={}
for s,t,a0,a1,dt in c.execute(q):
    d.setdefault((s,t,a0,a1),[]).append(dt)
for (s,t,a0,a1),L in d.items():
    anos=Counter(int(x[:4]) for x in L)
    fora={y:n for y,n in anos.items() if y<a0 or y>(a1 or a0)}
    fut=sum(1 for x in L if x>'2026-12-03')
    if fora or fut:
        print(s,t,a0,a1,'min',L[0],'max',L[-1],'anos',dict(sorted(anos.items())),'futuro',fut)
