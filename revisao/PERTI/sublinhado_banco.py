import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
print(c.execute("select co.slug, count(*), min(g.jogador) from gol g join partida p using(partida_id) join edicao e using(edicao_id) join competicao co using(competicao_id) where instr(g.jogador, '_') > 0 group by 1").fetchall())
