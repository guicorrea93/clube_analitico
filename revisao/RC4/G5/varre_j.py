# varredura: J da classificacao_final x jogos do clube na edicao (pacote), nas 4 ligas
import sys
from base import *
from collections import Counter, defaultdict
for s in sys.argv[1:] or ['chi-1','col-1','per-1','ecu-1']:
    nj = defaultdict(Counter)
    for r in pac(s, 'partidas'):
        if r['resultado_especial'] in ('anulado',): continue
        nj[r['temporada']][r['mandante']] += 1; nj[r['temporada']][r['visitante']] += 1
    out = []
    by = defaultdict(list)
    for r in pac(s, 'classificacao_final'): by[r['temporada']].append(r)
    for t, rs in by.items():
        if not nj[t]: continue
        d = [(r['clube'], r['jogos'], nj[t][r['clube']]) for r in rs if r['jogos'] and int(r['jogos']) != nj[t][r['clube']]]
        if d: out.append((t, len(d), len(rs), d[:3], rs[0]['fonte'][:40]))
    print(s, len(out))
    for o in out: print('  ', o)
