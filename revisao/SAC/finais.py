"""Finais, semifinais e pódio de cada edição das copas. Só leitura."""
import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
SL = sys.argv[1:] or ["arg-copa","chi-copa","col-copa","ecu-copa","par-copa","uru-copa","ven-copa"]
nome = dict(c.execute("select clube_id,nome from clube"))
for s in SL:
    print("=====", s)
    for eid,t,cp,vc,obs in c.execute("select edicao_id,temporada,campeao_id,vice_id,edicao.observacao from edicao join competicao using(competicao_id) where slug=? order by ano_inicio,temporada",(s,)).fetchall():
        top = c.execute("select posicao,clube_id from classificacao_final where edicao_id=? order by posicao limit 5",(eid,)).fetchall()
        print(f"--- {t}: camp {nome.get(cp)} | vice {nome.get(vc)} | top5 {[(p,nome[x]) for p,x in top]}")
        if obs: print("    obs:", obs[:300])
        fases = c.execute("select fase_id,ordem,nome from fase where edicao_id=? order by ordem desc limit 3",(eid,)).fetchall()
        for fid,o,fn in fases:
            if not any(k in fn for k in ("Final","Semifinal","3","quadrangular","pontos corridos","Fase única")): continue
            for r in c.execute("select data,mandante_id,gols_mandante,gols_visitante,visitante_id,penaltis_mandante,penaltis_visitante,resultado_especial,coalesce(observacao,''),fonte from partida where fase_id=? order by data",(fid,)):
                print(f"    [{fn}] {r[0]} {nome[r[1]]} {r[2]}-{r[3]} {nome[r[4]]} pen={r[5]}-{r[6]} esp={r[7]} obs={r[8][:150]} ({r[9]})")
