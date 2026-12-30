"""Revisão IRQ1/JOR1 (30/12/2026): datas fora do lugar: jogo com data a mais de 45 dias da mediana da sua rodada (mesma
fase/grupo), datas fora de ano_inicio..ano_fim, e jogos com "data entre" (D-228) que ainda têm data. Uso:
python -I revisao/IRQ1/datas.py <pasta>"""
import csv, re, sys, statistics
from collections import defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
rod = defaultdict(list); n228 = 0; n228d = 0; sem = defaultdict(int); tot = defaultdict(int)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    tot[j['temporada']] += 1
    if 'data entre' in j['observacao']:
        n228 += 1
        if j['data']: n228d += 1; print('D-228 com data:', j['temporada'], j['data'], j['mandante'], j['visitante'])
    if not j['data']: sem[j['temporada']] += 1; continue
    e = eds[j['temporada']]
    if not (e['ano_inicio'] <= j['data'][:4] <= e['ano_fim']): print('fora dos anos:', j['temporada'], j['data'], j['mandante'], j['visitante'])
    rod[(j['temporada'], j['fase'], j['grupo'], j['rodada'])].append(j)
print('D-228 ("data entre"):', n228, 'jogos;', n228d, 'com data')
for k, js in rod.items():
    if len(js) < 3 or not k[3]: continue
    o = [date.fromisoformat(j['data']).toordinal() for j in js]
    med = statistics.median(o)
    for j, x in zip(js, o):
        if abs(x - med) > 45:
            print(f"longe da rodada: {k[0]} {k[1]} {k[2]} r{k[3]} {j['data']} {j['mandante']} x {j['visitante']} (mediana {date.fromordinal(int(med))}) obs={j['observacao'][:80]}")
print('sem data por temporada:', {t: f'{sem[t]}/{tot[t]}' for t in tot if sem[t]})
