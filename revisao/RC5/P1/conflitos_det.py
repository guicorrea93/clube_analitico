import sys
from util import *
c = db()
slug, anos = sys.argv[1], sys.argv[2:]
for a in anos:
    r = c.execute("""select p.data, cl.nome from (select edicao_id, data, mandante_id cid from partida union all select edicao_id, data, visitante_id from partida) p
      join edicao e using(edicao_id) join competicao co using(competicao_id) join clube cl on cl.clube_id=p.cid
      where co.slug=? and e.temporada=? and p.data is not null group by 1,2 having count(*)>1""", (slug, a)).fetchall()
    for d, n in r:
        js = c.execute("""select p.data, m.nome, p.gols_mandante, p.gols_visitante, v.nome, f.nome, p.grupo, p.rodada from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
          join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id join fase f on f.fase_id=p.fase_id
          where co.slug=? and e.temporada=? and p.data=? and (m.nome=? or v.nome=?)""", (slug, a, d, n, n)).fetchall()
        print(a, n, js)
