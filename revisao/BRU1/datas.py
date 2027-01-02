"""Revisão BRU1 (02/01/2027; copiado de revisao/CAM1/datas.py; serve a BRU1, LAO1, MAC1, AFG1, NEP1): datas do pacote extraído: fora de ano_inicio..ano_fim, faixa por temporada, jogos sem data,
clube com 2 jogos em menos de 2 dias, jogo repetido (mesmo par no mesmo dia), notas D-228. Uso: python -I revisao/BRU1/datas.py <pasta>"""
import csv, sys, datetime as dt
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
js = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
por = defaultdict(list)
for j in js: por[j['temporada']].append(j)
for t, l in por.items():
    e = eds[t]; a, b = int(e['ano_inicio']), int(e['ano_fim'])
    ds = sorted(j['data'] for j in l if j['data'])
    sem = [j for j in l if not j['data']]
    fora = [j for j in l if j['data'] and not (a <= int(j['data'][:4]) <= b)]
    print(t, len(l), 'datas', ds[0] if ds else '-', ds[-1] if ds else '-', 'sem data', len(sem), 'com "data entre"', sum('data entre' in j['observacao'] for j in sem), 'fora do ano', len(fora))
    for j in fora[:5]: print('   FORA', j['id'], j['data'], j['mandante'], j['visitante'])
    cl = defaultdict(list)
    for j in l:
        if j['data']:
            d = dt.date.fromisoformat(j['data'])
            cl[j['mandante']].append((d, j)); cl[j['visitante']].append((d, j))
    for c, v in cl.items():
        v.sort(key=lambda x: x[0])
        for (d1, j1), (d2, j2) in zip(v, v[1:]):
            if (d2 - d1).days <= 1: print('   PERTO', c, d1, j1['mandante'], j1['gols_mandante'], '-', j1['gols_visitante'], j1['visitante'], '|', d2, j2['mandante'], j2['gols_mandante'], '-', j2['gols_visitante'], j2['visitante'], '|', j1['fase'], '/', j2['fase'])
    pr = defaultdict(list)
    for j in l: pr[(frozenset((j['mandante'], j['visitante'])), j['data'], j['fase'])].append(j)
    for kk, v in pr.items():
        if len(v) > 1 and kk[1]: print('   REPETIDO', [x['id'] for x in v])
