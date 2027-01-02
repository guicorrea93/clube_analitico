# SA21: clube com 2 jogos no mesmo dia (e jogo repetido), ec0e20ca x bcba5894, nas 4 que mudaram
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
def ler(c, s):
    return list(csv.DictReader(io.StringIO(subprocess.run(['git', 'show', f'{c}:data/coleta/{s}/pacote/partidas.csv'], capture_output=True, check=True).stdout.decode('utf-8'))))
for s in 'arg-1 arg-2 chi-1 chi-2'.split():
    res = {}
    for c in ('bcba5894', 'ec0e20ca'):
        P = ler(c, s)
        cd = Counter((r['temporada'], x, r['data']) for r in P if r['data'] for x in (r['mandante'], r['visitante']))
        rep = Counter((r['temporada'], r['data'], frozenset((r['mandante'], r['visitante']))) for r in P if r['data'])
        res[c] = ({k for k, v in cd.items() if v > 1}, {k for k, v in rep.items() if v > 1}, sum(1 for r in P if r['mandante'] == r['visitante']))
    a, b = res['bcba5894'], res['ec0e20ca']
    print(s, '2 no dia: base', len(a[0]), 'novo', len(b[0]), 'novos', sorted(b[0] - a[0]), '| repetidos base', len(a[1]), 'novo', len(b[1]), 'novos', [tuple(x) for x in b[1] - a[1]], '| contra ele mesmo', b[2])
