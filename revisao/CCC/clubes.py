import sqlite3, unicodedata, re, sys
from collections import defaultdict
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
def k(n): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',n).encode('ascii','ignore').decode().lower())
todos=defaultdict(list)
for cid,n,p in c.execute('select clube_id,nome,(select codigo from pais where pais_id=clube.pais_id) from clube'):
    todos[k(n)].append((cid,n,p))
for s in sys.argv[1:]:
    print('=====',s)
    q='''select distinct cl.clube_id,cl.nome,(select codigo from pais where pais_id=cl.pais_id),cl.cidade,cl.regiao,
    (select count(distinct edicao_id) from classificacao_final f where f.clube_id=cl.clube_id and f.edicao_id in (select edicao_id from edicao where competicao_id=co.competicao_id)) ne,
    (select group_concat(distinct co2.slug) from classificacao_final f2 join edicao e2 using(edicao_id) join competicao co2 on co2.competicao_id=e2.competicao_id where f2.clube_id=cl.clube_id) outras
    from competicao co join edicao e on e.competicao_id=co.competicao_id
    join (select edicao_id,mandante_id cid from partida union select edicao_id,visitante_id from partida union select edicao_id,clube_id from classificacao_final) x on x.edicao_id=e.edicao_id
    join clube cl on cl.clube_id=x.cid where co.slug=? order by cl.nome'''
    for r in c.execute(q,(s,)):
        hom=[f'{n}({p})' for cid,n,p in todos[k(r[1])] if cid!=r[0]]
        print(' | '.join(map(str,r)), ('  HOMONIMO: '+', '.join(hom)) if hom else '')
