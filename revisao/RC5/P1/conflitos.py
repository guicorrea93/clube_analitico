# clube com 2 jogos no mesmo dia, por competicao/ano; e jogos sem data
import sys
from util import *
c = db()
def conflitos(slug):
    q = """select e.temporada, p.data, cl, count(*) from (
      select edicao_id, data, mandante_id cl from partida union all select edicao_id, data, visitante_id from partida) p
      join edicao e using(edicao_id) join competicao co using(competicao_id)
      where co.slug=? and p.data is not null group by 1,2,3 having count(*)>1"""
    r = c.execute(q, (slug,)).fetchall()
    por = {}
    for t, d, cl, n in r: por[t] = por.get(t, 0) + 1
    return por
def semdata(slug):
    return dict(c.execute("""select e.temporada, count(*) from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
      where co.slug=? and p.data is null group by 1""", (slug,)).fetchall())
for s in sys.argv[1:]:
    print(s, "conflitos (clube-dia) por ano:", conflitos(s))
    print(s, "sem data por ano:", semdata(s))
