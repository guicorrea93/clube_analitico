import sqlite3, sys
con = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
slug = sys.argv[1]
q = """select e.temporada, e.nome_oficial, e.num_clubes, e.pontos_vitoria, e.oficial, c1.nome, c2.nome,
 (select count(*) from partida p where p.edicao_id=e.edicao_id),
 (select cl.nome from classificacao_final cf join clube cl on cl.clube_id=cf.clube_id where cf.edicao_id=e.edicao_id and cf.posicao=1),
 (select cl.nome from classificacao_final cf join clube cl on cl.clube_id=cf.clube_id where cf.edicao_id=e.edicao_id and cf.posicao=2),
 (select count(*) from classificacao_final cf where cf.edicao_id=e.edicao_id)
 from edicao e join competicao c on c.competicao_id=e.competicao_id
 left join clube c1 on c1.clube_id=e.campeao_id left join clube c2 on c2.clube_id=e.vice_id
 where c.slug=? order by e.ano_inicio, e.temporada"""
for r in con.execute(q,(slug,)):
    print(" | ".join("" if x is None else str(x) for x in r))
