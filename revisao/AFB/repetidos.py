"""Detalha jogos repetidos (mesmo par e data) e clubes com 2 jogos no mesmo dia (grupo AFB)."""
import sqlite3, sys
sys.stdout.reconfigure(encoding='utf-8')
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
Q = """select co.slug, e.temporada, f.nome, p.rodada, p.data, m.nome, p.gols_mandante, p.gols_visitante, v.nome, p.resultado_especial, p.fonte, p.fonte_id, substr(coalesce(p.observacao,''),1,90)
from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f using(fase_id)
join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id
where co.slug in ('rsa-1','nga-1','gha-1','cmr-1') and exists (select 1 from partida q where q.edicao_id=p.edicao_id and q.partida_id<>p.partida_id and q.data=p.data and
 ({cond}))
order by 1,2,5,6"""
modo = sys.argv[1] if len(sys.argv) > 1 else 'rep'
cond = "q.mandante_id=p.mandante_id and q.visitante_id=p.visitante_id" if modo == 'rep' else \
       "(q.mandante_id in (p.mandante_id,p.visitante_id) or q.visitante_id in (p.mandante_id,p.visitante_id))"
for r in c.execute(Q.format(cond=cond)):
    print(*r, sep=' | ')
