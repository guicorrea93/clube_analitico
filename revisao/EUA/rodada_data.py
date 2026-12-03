"""Jogos cuja data foge muito da data mediana da sua rodada (data trocada entre ida e volta, rodada errada)."""
import sqlite3, statistics, datetime
from collections import defaultdict
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
for slug in ["ned-1", "sco-1", "bel-1"]:
    rows = c.execute("""select e.temporada, f.nome, p.rodada, p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante
      from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f using(fase_id)
      where co.slug=? and p.rodada is not null and p.data is not null and p.data not like '0000%'""", (slug,)).fetchall()
    g = defaultdict(list)
    for t, f, r, d, m, v, gm, gv in rows: g[(t, f, r)].append((d, m, v, gm, gv))
    n = 0
    for (t, f, r), js in sorted(g.items()):
        ords = [datetime.date.fromisoformat(d).toordinal() for d, *_ in js]
        med = statistics.median(ords)
        for (d, m, v, gm, gv), o in zip(js, ords):
            if abs(o - med) > 45:
                n += 1
                print(slug, t, f, "rodada", r, d, nome[m], f"{gm}-{gv}", nome[v], f"(mediana da rodada {datetime.date.fromordinal(int(med))})")
    print("##", slug, n)
