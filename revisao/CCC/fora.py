"""Jogos dos clubes que jogaram e não estão na classificação final: fase, data, placar."""
import sqlite3, sys
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
s=sys.argv[1]; temps=sys.argv[2:]
for t in temps:
    e=c.execute('select edicao_id from edicao join competicao using(competicao_id) where slug=? and temporada=?',(s,t)).fetchone()[0]
    cl=set(r[0] for r in c.execute('select clube_id from classificacao_final where edicao_id=?',(e,)))
    rows=c.execute('''select f.nome,p.data,(select nome from clube where clube_id=p.mandante_id),p.gols_mandante,p.gols_visitante,(select nome from clube where clube_id=p.visitante_id),p.mandante_id,p.visitante_id,p.resultado_especial,p.fonte_id
      from partida p left join fase f using(fase_id) where p.edicao_id=? order by p.data''',(e,)).fetchall()
    fases={}
    for r in rows: fases.setdefault(r[0],0); fases[r[0]]+=1
    print('==',s,t,'fases:',fases)
    for r in rows:
        if r[6] not in cl or r[7] not in cl:
            print('   ',r[0],r[1],r[2],r[3],'x',r[4],r[5],r[8] or '',r[9])
