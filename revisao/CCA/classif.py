import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
slug, temps = sys.argv[1], sys.argv[2:]
for t in temps:
    r = db.execute("select e.edicao_id, e.observacao, e.formato from edicao e join competicao c using(competicao_id) where c.slug=? and e.temporada=?", (slug, t)).fetchall()
    for eid, obs, fmt in r:
        print("==", slug, t, "|", fmt, "|", obs)
        for row in db.execute("""select cf.posicao, c.nome, cf.jogos, cf.vitorias, cf.empates, cf.derrotas, cf.gols_pro, cf.gols_contra, cf.pontos, cf.ajuste_pontos, cf.situacao, cf.fonte, cf.observacao
            from classificacao_final cf join clube c using(clube_id) where edicao_id=? order by posicao""", (eid,)):
            print("  ", *row)
