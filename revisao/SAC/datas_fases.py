"""Mesma data em fases diferentes de mata-mata da mesma edição (data herdada de um título anterior). Só leitura."""
import sqlite3, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
SL = sys.argv[1:] or ["arg-copa","chi-copa","col-copa","ecu-copa","par-copa","uru-copa","ven-copa"]
tot = defaultdict(int)
for s in SL:
    for t, d, fases, n, fontes in c.execute("""select e.temporada, p.data, group_concat(distinct f.nome), count(*), group_concat(distinct substr(coalesce(p.fonte_id,p.fonte),1,14)) from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f using(fase_id)
          where co.slug=? and p.data is not null group by e.edicao_id, p.data having count(distinct f.fase_id) > 1 order by e.ano_inicio, p.data""", (s,)):
        print(f"{s}\t{t}\t{d}\t{n} jogos\t{fases}\t{fontes}")
        tot[s] += n
print(dict(tot))
