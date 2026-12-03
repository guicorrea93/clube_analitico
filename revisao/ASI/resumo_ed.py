import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
slug = sys.argv[1]
for eid, t in c.execute("select edicao_id, temporada from edicao e join competicao co using(competicao_id) where co.slug=? order by ano_inicio", (slug,)).fetchall():
    reb = [r[0] for r in c.execute("select cl.nome from classificacao_final cf join clube cl using(clube_id) where edicao_id=? and situacao like 'rebaix%' order by posicao", (eid,))]
    sit = sorted(set(r[0] or '' for r in c.execute("select situacao from classificacao_final where edicao_id=?", (eid,))))
    art = [f"{r[0]} ({r[1]}) {r[2]}" for r in c.execute("select a.jogador, cl.nome, a.gols from artilheiro a left join clube cl using(clube_id) where edicao_id=?", (eid,))]
    print(t, "| reb:", ", ".join(reb), "| art:", "; ".join(art), "| sit:", sit)
