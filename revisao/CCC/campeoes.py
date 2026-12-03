import sqlite3, sys
c=sqlite3.connect('file:db/futebol.db?mode=ro',uri=True)
for s in sys.argv[1:]:
    print('=====',s)
    q='''select e.temporada,e.nome_oficial,(select nome from clube where clube_id=e.campeao_id),(select nome from clube where clube_id=e.vice_id),
    (select count(*) from partida p where p.edicao_id=e.edicao_id),(select count(*) from classificacao_final f where f.edicao_id=e.edicao_id),e.pontos_vitoria,e.formato,e.oficial
    from edicao e join competicao co on co.competicao_id=e.competicao_id where co.slug=? order by e.ano_inicio,e.edicao_id'''
    for r in c.execute(q,(s,)):
        print(' | '.join(str(x) for x in r))
