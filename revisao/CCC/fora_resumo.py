"""Clubes que jogaram e não estão na classificação: nº de jogos do clube x mediana dos clubes da tabela, fases."""
import sqlite3, statistics
from collections import Counter, defaultdict
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
for s in ['jam-1','cuw-1','hai-1','tri-1','sur-1']:
    for e,t,fmt in c.execute('select edicao_id,temporada,formato from edicao join competicao using(competicao_id) where slug=? order by ano_inicio,edicao_id',(s,)).fetchall():
        cl=set(r[0] for r in c.execute('select clube_id from classificacao_final where edicao_id=?',(e,)))
        n=Counter(); fz=defaultdict(Counter)
        for m,v,f in c.execute('select mandante_id,visitante_id,(select nome from fase where fase_id=p.fase_id) from partida p where edicao_id=?',(e,)):
            for x in (m,v): n[x]+=1; fz[x][f]+=1
        fora=[x for x in n if x not in cl]
        if not fora: continue
        med=statistics.median([n[x] for x in cl if x in n] or [0])
        nomes={i:nm for i,nm in c.execute('select clube_id,nome from clube')}
        print(s,t,f'[{fmt}] classif={len(cl)} med_jogos={med}', '; '.join(f'{nomes[x]} {n[x]}j {dict(fz[x])}' for x in fora))
