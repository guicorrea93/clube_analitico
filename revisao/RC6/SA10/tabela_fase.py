"""Tabela de uma fase pelos jogos do pacote: python tabela_fase.py <partidas.csv> <temporada> <fase> [grupo]"""
import csv, sys
from collections import defaultdict
p, t, f = sys.argv[1:4]
g = sys.argv[4] if len(sys.argv) > 4 else None
T = defaultdict(lambda: [0]*7)
for r in csv.DictReader(open(p, encoding='utf-8')):
    if r['temporada'] != t or r['fase'] != f or (g and r['grupo'] != g):
        continue
    if r['gols_mandante'] == '' :
        print('sem placar', r['id'], r['mandante'], r['visitante'], r['resultado_especial']); continue
    a, b = int(r['gols_mandante']), int(r['gols_visitante'])
    for c, x, y in ((r['mandante'], a, b), (r['visitante'], b, a)):
        s = T[c]; s[0] += 1; s[4] += x; s[5] += y
        if x > y: s[1] += 1; s[6] += 3
        elif x == y: s[2] += 1; s[6] += 1
        else: s[3] += 1
for c, s in sorted(T.items(), key=lambda kv: (-kv[1][6], -(kv[1][4]-kv[1][5]))):
    print(f'{c:35s} J{s[0]} {s[1]}-{s[2]}-{s[3]} {s[4]}-{s[5]} {s[6]}')
