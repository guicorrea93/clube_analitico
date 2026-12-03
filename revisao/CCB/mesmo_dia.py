"""Lista os jogos de um clube com 2+ jogos na mesma data (por edição), com fase/rodada/fonte. Uso: python -I revisao/CCB/mesmo_dia.py slug [temporada]"""
import sqlite3, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
slug = sys.argv[1]; temp = sys.argv[2] if len(sys.argv) > 2 else None
nome = dict(c.execute("select clube_id, nome from clube"))
q = """select e.temporada, p.data, f.nome, p.grupo, p.rodada, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, p.fonte
from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) left join fase f on f.fase_id=p.fase_id
where co.slug=? and p.data is not null""" + (" and e.temporada=?" if temp else "")
rows = c.execute(q, (slug, temp) if temp else (slug,)).fetchall()
d = defaultdict(list)
for r in rows:
    for cl in (r[5], r[6]): d[(r[0], r[1], cl)].append(r)
tipos = defaultdict(int)
for (t, dt, cl), js in sorted(d.items()):
    if len(js) > 1:
        fases = tuple(sorted({j[2] for j in js}))
        tipos[fases] += 1
        if temp or len(sys.argv) > 3:
            print(t, dt, nome[cl])
            for j in js: print("    ", j[2], j[3], "r", j[4], nome[j[5]], j[7], "x", j[8], nome[j[6]], j[9])
for k, v in sorted(tipos.items(), key=lambda x: -x[1]): print(v, k)
