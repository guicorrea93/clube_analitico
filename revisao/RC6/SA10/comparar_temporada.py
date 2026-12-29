"""Compara os jogos de uma temporada (base x atual) pela chave mandante+visitante (+data se repetir).
python comparar_temporada.py <partidas_base> <partidas_atual> <temporada> [fase]"""
import csv, sys
from collections import defaultdict
b, a, t = sys.argv[1:4]
f = sys.argv[4] if len(sys.argv) > 4 else None
def ler(p):
    d = defaultdict(list)
    for r in csv.DictReader(open(p, encoding='utf-8')):
        if r['temporada'] == t and (not f or r['fase'] == f):
            d[(r['mandante'], r['visitante'])].append(r)
    return d
B, A = ler(b), ler(a)
C = ('fase','grupo','rodada','data','gols_mandante','gols_visitante','penaltis_mandante','penaltis_visitante','resultado_especial','fonte_id')
for k in sorted(set(B) | set(A)):
    lb, la = B.get(k, []), A.get(k, [])
    if len(lb) != len(la):
        print('QTD', k, len(lb), '->', len(la), [tuple(r[c] for c in C) for r in lb], '=>', [tuple(r[c] for c in C) for r in la])
        continue
    for x, y in zip(sorted(lb, key=lambda r: r['data']+r['fonte_id']), sorted(la, key=lambda r: r['data']+r['fonte_id'])):
        dif = [(c, x[c], y[c]) for c in C if x[c] != y[c] and c != 'fonte_id']
        if dif:
            print('DIF', k, dif, '| obs:', y['observacao'][:120])
