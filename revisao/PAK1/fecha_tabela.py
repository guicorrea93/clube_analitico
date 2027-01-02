"""Revisão PAK1 (02/01/2027; serve às ligas do AS27): a tabela calculada dos jogos do pacote x as tabelas publicadas guardadas
(tabelas_publicadas.csv), por temporada e fase de liga. Mostra as linhas que não fecham.
Uso: python -I revisao/PAK1/fecha_tabela.py <pasta do pacote> [temporada ...]"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
so = set(sys.argv[2:])
L = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
calc = defaultdict(lambda: [0, 0, 0, 0, 0])
for j in L('partidas.csv'):
    if so and j['temporada'] not in so: continue
    if j['gols_mandante'] == '': continue
    a, b = int(j['gols_mandante']), int(j['gols_visitante'])
    for c, gp, gc in ((j['mandante'], a, b), (j['visitante'], b, a)):
        s = calc[(j['temporada'], j['fase'], j['grupo'], c)]
        s[0] += 1; s[3] += gp; s[4] += gc
        s[1 if gp > gc else (2 if gp == gc else 0) + (0 if gp > gc else 0)] += 0
        if gp > gc: s[1] += 1
        elif gp == gc: s[2] += 1
tot = ok = 0
por = defaultdict(lambda: [0, 0])
for r in L('tabelas_publicadas.csv'):
    if so and r['temporada'] not in so: continue
    if not r['jogos']: continue
    s = calc.get((r['temporada'], r['fase'], r['grupo'], r['clube']))
    if s is None: continue
    tot += 1; por[r['temporada']][0] += 1
    pub = (int(r['jogos']), int(r['vitorias'] or 0), int(r['empates'] or 0), int(r['gols_pro'] or 0), int(r['gols_contra'] or 0))
    cc = (s[0], s[1], s[2], s[3], s[4])
    if pub == cc: ok += 1; por[r['temporada']][1] += 1
    else: print(r['temporada'], r['fase'], r['grupo'], r['clube'], 'publicada', pub, 'jogos', cc, '|', r['fonte'][:60])
print('linhas', tot, 'fecham', ok)
print({k: v for k, v in por.items() if v[0] != v[1]})
