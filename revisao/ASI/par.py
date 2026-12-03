import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
slug, temp, a, b = sys.argv[1:5]
for r in c.execute("""select p.data, p.rodada, f.nome, cm.nome, p.gols_mandante, p.gols_visitante, cv.nome, p.resultado_especial, p.fonte, p.observacao, p.gols_texto
 from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f on f.fase_id=p.fase_id
 join clube cm on cm.clube_id=p.mandante_id join clube cv on cv.clube_id=p.visitante_id
 where co.slug=? and e.temporada=? and ((cm.nome like ? and cv.nome like ?) or (cm.nome like ? and cv.nome like ?)) order by p.data""", (slug, temp, a, b, b, a)):
    print(r)
