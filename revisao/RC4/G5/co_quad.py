# CO-002 / D-02 A: 3º e 4º = 2º colocados dos quadrangulares (tabela da última fase de liga)?
from base import *
from collections import defaultdict
P = pac('col-1', 'partidas'); C = pac('col-1', 'classificacao_final')
eds = sorted({r['temporada'] for r in P if r['fase'] == 'Quadrangulares semifinais'})
ruim = []
for t in eds:
    g = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))
    pv = 3 if int(t[:4]) >= 1995 else 2
    for r in P:
        if r['temporada'] == t and r['fase'] == 'Quadrangulares semifinais' and r['gols_mandante'] != '':
            a, b = int(r['gols_mandante']), int(r['gols_visitante'])
            for c, x, y in ((r['mandante'], a, b), (r['visitante'], b, a)):
                s = g[r['grupo']][c]; s[0] += pv if x > y else 1 if x == y else 0; s[1] += x - y; s[2] += x
    cl = [r['clube'] for r in sorted([r for r in C if r['temporada'] == t], key=lambda r: int(r['posicao']))]
    fin = set(cl[:2])
    seg = []
    for gr, tb in g.items():
        ordem = sorted(tb, key=lambda c: (-tb[c][0], -tb[c][1], -tb[c][2]))
        seg += [(c, tb[c][0], gr) for c in ordem if c not in fin][:1] if any(c in fin for c in ordem[:1]) else [(c, tb[c][0], gr) for c in ordem[1:2]]
    esperado = {c for c, _, _ in seg}
    if set(cl[2:4]) != esperado:
        ruim.append((t, 'pacote 3º/4º', cl[2:4], 'quadrangular (2º de cada grupo, sem os finalistas)', seg))
print(len(eds), 'edições com quadrangulares;', len(ruim), 'com 3º/4º diferente')
for x in ruim: print(' ', x)
