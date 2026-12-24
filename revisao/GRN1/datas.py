"""Revisão GRN1 (24/12/2026): datas do pacote da grn-1 que destoam da rodada (mais de 30 dias da mediana da rodada) ou que
caem antes do 1º jogo da rodada 1; clube com 2 jogos no mesmo dia; jogo repetido (mesmo par e mesma data). Só leitura.
Uso (raiz): python -I revisao/GRN1/datas.py"""
import csv, statistics, sys
from collections import Counter, defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
rs = list(csv.DictReader(open('data/coleta/grn-1/pacote/partidas.csv', encoding='utf-8')))
rod = defaultdict(list)
for r in rs:
    if r['data'] and r['rodada']:
        rod[(r['temporada'], r['fase'], r['rodada'])].append(r)
ini = {}
for (t, f, k), l in rod.items():
    if k == '1': ini[t] = min(date.fromisoformat(r['data']) for r in l)
for (t, f, k), l in sorted(rod.items()):
    med = statistics.median(date.fromisoformat(r['data']).toordinal() for r in l)
    for r in l:
        d = date.fromisoformat(r['data'])
        if abs(d.toordinal() - med) > 30 or (t in ini and d < ini[t]):
            print('DESTOA', t, 'r' + k, r['data'], r['mandante'], 'x', r['visitante'], f"{r['gols_mandante']}-{r['gols_visitante']}",
                  'mediana da rodada', date.fromordinal(int(med)), '| 1º jogo', ini.get(t), '|', r['fonte_id'], r['observacao'][:50])
dia = Counter()
for r in rs:
    if r['data']:
        dia[(r['temporada'], r['data'], r['mandante'])] += 1; dia[(r['temporada'], r['data'], r['visitante'])] += 1
for k, n in dia.items():
    if n > 1: print('2 JOGOS NO DIA', k, n)
par = Counter((r['temporada'], r['data'], frozenset((r['mandante'], r['visitante']))) for r in rs if r['data'])
for k, n in par.items():
    if n > 1: print('REPETIDO', k, n)
