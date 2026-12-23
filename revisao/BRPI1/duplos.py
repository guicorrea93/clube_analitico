"""Revisão BRPI1/BRAC1 (23/12/2026): jogos em dobro no pacote (defeitos BRPA1-002/003, BRAL1-003, RC5-002 a 004):
(a) o mesmo par (qualquer mando) com o mesmo placar em datas a até 10 dias; (b) a mesma data+par em duas edições;
(c) por fonte: jogos do ogol numa edição que tem página da RSSSF. Só leitura. Uso (raiz): python -I revisao/BRPI1/duplos.py <slug>"""
import csv, sys
from collections import defaultdict, Counter
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
J = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
d = lambda s: date.fromisoformat(s)
por = defaultdict(list)
for j in J:
    por[(j['temporada'], frozenset((j['mandante'], j['visitante'])))].append(j)
print('# (a) mesmo par e placar a até 10 dias')
for (t, par), js in por.items():
    js = [j for j in js if j['data']]
    for i in range(len(js)):
        for k in range(i + 1, len(js)):
            a, b = js[i], js[k]
            pa = {a['mandante']: a['gols_mandante'], a['visitante']: a['gols_visitante']}
            pb = {b['mandante']: b['gols_mandante'], b['visitante']: b['gols_visitante']}
            if pa == pb and abs((d(a['data']) - d(b['data'])).days) <= 10:
                print(t, a['data'], a['mandante'], a['gols_mandante'], 'x', a['gols_visitante'], a['visitante'], a['fase'], a['fonte'], '|', b['data'], b['mandante'], b['fase'], b['fonte'])
print('# (b) mesma data e par em duas edições')
c = defaultdict(set)
for j in J:
    if j['data']:
        c[(j['data'], frozenset((j['mandante'], j['visitante'])))].add(j['temporada'])
for k_, v in c.items():
    if len(v) > 1:
        print(k_[0], sorted(k_[1]), sorted(v))
print('# (c) fontes por edição')
f = defaultdict(Counter)
for j in J:
    f[j['temporada']][j['fonte']] += 1
for t in sorted(f):
    if len(f[t]) > 1:
        print(t, dict(f[t]))
