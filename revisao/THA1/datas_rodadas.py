"""Revisão THA1: datas do pacote tha-1 por temporada (primeira, última, meses) e jogos a mais de 120 dias da mediana da
sua rodada (regressão da Ásia de 10/12, RC5-051 a 053). Só leitura. Uso (raiz): python -I revisao/THA1/datas_rodadas.py"""
import csv, datetime, statistics, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/tha-1/pacote/'
js = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
por = defaultdict(list)
for j in js:
    por[j['temporada']].append(j)
d = lambda s: datetime.date.fromisoformat(s)
for tp, l in por.items():
    ds = sorted(d(j['data']) for j in l if j['data'])
    meses = Counter(x.strftime('%Y-%m') for x in ds)
    print(tp, len(l), ds[0], ds[-1], ' '.join(f'{k}:{v}' for k, v in sorted(meses.items())))
    rod = defaultdict(list)
    for j in l:
        if j['data']:
            rod[(j['fase'], j['rodada'])].append(j)
    for k, rj in rod.items():
        if not k[1]:
            continue
        med = statistics.median_low([d(j['data']) for j in rj])
        for j in rj:
            dd = (d(j['data']) - med).days
            if abs(dd) > 120:
                print('   LONGE', tp, k, j['data'], j['mandante'], j['visitante'], f'{dd:+d} dias da mediana {med}')
    # rodada fora de ordem de data
    meds = sorted((int(k[1]), statistics.median_low([d(j['data']) for j in rj])) for k, rj in rod.items() if k[1].isdigit())
    for (r1, m1), (r2, m2) in zip(meds, meds[1:]):
        if m2 < m1 - datetime.timedelta(days=20):
            print('   RODADA FORA DE ORDEM', tp, r1, m1, r2, m2)
