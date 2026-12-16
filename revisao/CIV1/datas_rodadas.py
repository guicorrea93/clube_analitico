"""Revisão CIV1: datas x rodadas no pacote civ-1: mediana de cada rodada e jogos a mais de 45 dias da mediana da própria
rodada (ano ou mês errado, adiados); rodadas cuja mediana anda para trás. Só leitura.
Uso (raiz): python -I revisao/CIV1/datas_rodadas.py > revisao/CIV1/datas_rodadas.txt"""
import csv, sys, statistics, datetime as dt
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
js = defaultdict(lambda: defaultdict(list))
for j in csv.DictReader(open('data/coleta/civ-1/pacote/partidas.csv', encoding='utf-8')):
    if j['data'] and j['rodada']:
        js[j['temporada']][(j['fase'], j['grupo'] if j['fase'] != 'Primeira fase' else '', int(j['rodada']))].append(j)
for t, rods in js.items():
    meds = {}
    for k, l in rods.items():
        ds = sorted(dt.date.fromisoformat(j['data']).toordinal() for j in l)
        meds[k] = ds[(len(ds) - 1) // 2]
        for j in l:
            d = dt.date.fromisoformat(j['data']).toordinal()
            if abs(d - meds[k]) > 45:
                print(t, 'longe da rodada', k, j['data'], 'mediana', dt.date.fromordinal(meds[k]), j['mandante'], 'x', j['visitante'], j['observacao'][:60], j['fonte_id'], sep='\t')
    for fase in {k[0] for k in meds}:
        ks = sorted(k for k in meds if k[0] == fase)
        for a, b in zip(ks, ks[1:]):
            if a[1] == b[1] and meds[b] < meds[a] - 20:
                print(t, 'rodada para trás', fase, a, dt.date.fromordinal(meds[a]), b, dt.date.fromordinal(meds[b]), sep='\t')
