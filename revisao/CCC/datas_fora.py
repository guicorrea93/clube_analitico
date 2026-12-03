import sqlite3
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
q='''select co.slug,e.temporada,e.ano_inicio,e.ano_fim,p.data,f.nome,(select nome from clube where clube_id=p.mandante_id),(select nome from clube where clube_id=p.visitante_id),p.gols_mandante,p.gols_visitante,p.fonte_id
from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) left join fase f on f.fase_id=p.fase_id
where co.slug in ('jam-1','cuw-1','hai-1','tri-1','sur-1') and p.data is not null and p.data!=''
and (cast(substr(p.data,1,4) as int) < e.ano_inicio or cast(substr(p.data,1,4) as int) > coalesce(e.ano_fim,e.ano_inicio)+0 or p.data > '2026-12-03')
order by 1,2,5'''
from collections import Counter
cnt=Counter()
for r in c.execute(q):
    cnt[(r[0],r[1])]+=1
    print(' | '.join(map(str,r)))
print(cnt)
q2='''select co.slug,count(*),sum(p.data is null or p.data='') from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where co.slug in ('jam-1','cuw-1','hai-1','tri-1','sur-1') group by 1'''
print(list(c.execute(q2)))
