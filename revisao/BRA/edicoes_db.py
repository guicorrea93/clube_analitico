"""Lista as edições (campeão, vice, co-campeões, jogos, clubes, oficial) das competições do grupo BRA, do banco (só leitura).
Uso: python -I revisao/BRA/edicoes_db.py [slug ...]"""
import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
SLUGS = sys.argv[1:] or ["bra-rj-1", "bra-mg-1", "bra-rs-1", "bra-pr-1"]
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
for s in SLUGS:
    print("==", s)
    for eid, temp, camp, vice, co, of, pv, nc, obs in c.execute("""select e.edicao_id, temporada, campeao_id, vice_id, co_campeao_id, oficial, pontos_vitoria, num_clubes, e.observacao
        from edicao e join competicao k using(competicao_id) where slug=? order by ano_inicio, edicao_id""", (s,)):
        nj = c.execute("select count(*) from partida where edicao_id=?", (eid,)).fetchone()[0]
        cos = [nome[x] for (x,) in c.execute("select clube_id from edicao_co_campeao where edicao_id=?", (eid,))]
        top = c.execute("select posicao, clube_id from classificacao_final where edicao_id=? order by posicao limit 3", (eid,)).fetchall()
        print(f"{temp}\tC={nome.get(camp)}\tV={nome.get(vice)}\tCO={'/'.join(cos)}\tof={of}\tpv={pv}\tclubes={nc}\tjogos={nj}\ttop3={[nome[b] for a,b in top]}")
