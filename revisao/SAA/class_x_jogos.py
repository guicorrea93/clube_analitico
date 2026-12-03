"""Classificação final x jogos de cada clube na edição (sem fases 'Desempate'). Mostra as edições em que o J da classificação
difere do número de jogos do clube no banco (classificação de uma fase só, ou tabela que não soma tudo).
Uso: python -I revisao/SAA/class_x_jogos.py <slug>"""
import sqlite3, sys
from collections import Counter
slug = sys.argv[1]
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
for eid, t in c.execute("select edicao_id, temporada from edicao e join competicao co using(competicao_id) where co.slug=? order by ano_inicio, edicao_id", (slug,)).fetchall():
    jg = Counter()
    for m, v in c.execute("select p.mandante_id, p.visitante_id from partida p join fase f using(fase_id) where p.edicao_id=? and f.nome not like 'Desempate%' and p.gols_mandante is not null", (eid,)):
        jg[m] += 1; jg[v] += 1
    if not jg: continue
    cf = c.execute("select posicao, clube_id, jogos, coalesce(fonte,'') from classificacao_final where edicao_id=? order by posicao", (eid,)).fetchall()
    dif = [(p, nome[x], j, jg.get(x, 0)) for p, x, j, f in cf if j is not None and j != jg.get(x, 0)]
    fontes = Counter(f.split(" (")[0] for *_, f in cf)
    if dif:
        print(f"{t:18} {len(dif)}/{len(cf)} clubes com J != jogos; fonte: {dict(fontes)}; ex.: {dif[:3]}")
