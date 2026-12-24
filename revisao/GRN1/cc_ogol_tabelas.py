"""Revisão GRN1 (24/12/2026, revisor cc): soma os jogos do ogol (cache da coleta) por temporada (anos do edicoes.csv) e compara
o 1º e o 2º (e os pontos de cada clube) com a classificação do pacote. 3 pontos por vitória. Só leitura.
Uso (raiz): python -I revisao/GRN1/cc_ogol_tabelas.py <slug> <temporada> [...]"""
import csv, glob, json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
datas = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['data']:
        datas[j['temporada']].append(j['data'])
C = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    C[r['temporada']].append(r)
og, vis = [], set()
for f in glob.glob(f'data/cache/ogol-{S}/*.json'):
    for o in json.load(open(f, encoding='utf-8')):
        if isinstance(o, dict) and o.get('data') and o['id'] not in vis and o.get('gols_mandante') is not None:
            vis.add(o['id']); og.append(o)
for t in sys.argv[2:]:
    a, b = min(datas[t]), max(datas[t])
    tab = defaultdict(lambda: [0, 0, 0])
    n = 0
    for o in og:
        if a <= o['data'] <= b:
            m, v = mapa.get(o['mandante'], o['mandante']), mapa.get(o['visitante'], o['visitante'])
            gm, gv = o['gols_mandante'], o['gols_visitante']
            n += 1
            for c, gp, gc in ((m, gm, gv), (v, gv, gm)):
                tab[c][0] += 1; tab[c][1] += 3 if gp > gc else (1 if gp == gc else 0); tab[c][2] += gp - gc
    ordem = sorted(tab, key=lambda c: (-tab[c][1], -tab[c][2]))
    pac = sorted(C[t], key=lambda r: int(r['posicao']))
    pp = {r['clube']: r['pontos'] for r in pac}
    print(t, f'({a}..{b}, {n} jogos do ogol)', '| ogol 1º/2º:', ordem[:2], '| pacote 1º/2º:', [r['clube'] for r in pac[:2]],
          '| campeão/vice da edição:', eds[t]['campeao'], '/', eds[t]['vice'])
    print('   pontos ogol x pacote:', ', '.join(f"{c} {tab[c][1]}x{pp.get(c, '-')}" for c in ordem))
