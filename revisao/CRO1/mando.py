"""Revisão CRO1: equilíbrio de mando por par em cada fase (3 e 4 turnos). Só leitura.
Uso (raiz): python -I revisao/CRO1/mando.py"""
import csv, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/cro-1/pacote/'
js = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
por = defaultdict(list)
for j in js:
    por[(j['temporada'], j['fase'])].append(j)
for (t, f), l in sorted(por.items()):
    par = defaultdict(Counter)
    for j in l:
        k = tuple(sorted((j['mandante'], j['visitante'])))
        par[k][j['mandante']] += 1
    ns = Counter(sum(c.values()) for c in par.values())
    casa = Counter(j['mandante'] for j in l)
    fora = Counter(j['visitante'] for j in l)
    clubes = set(casa) | set(fora)
    # pares desequilibrados: diferença >1, ou n par com diferença != 0
    ruins = []
    for k, c in par.items():
        n = sum(c.values()); a = c[k[0]]; b = c[k[1]]
        if abs(a - b) > (n % 2):
            ruins.append(f"{k[0]} {a} x {b} {k[1]}")
    desb = {x: casa[x] - fora[x] for x in clubes if abs(casa[x] - fora[x]) > 1}
    if ruins or desb:
        print(t, f, 'jogos', len(l), 'por par', dict(ns))
        for r in ruins: print('   par', r)
        if desb: print('   casa-fora', desb)
