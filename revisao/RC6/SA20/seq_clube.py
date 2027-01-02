# SA20: datas novas da chi-1 (solofutbol) fora da sequência de rodadas do clube (jogo de rodada anterior com data depois
# de 2+ rodadas seguintes = adiado; jogo de rodada posterior com data antes de rodada anterior = suspeito)
import csv, sys
from collections import defaultdict
R = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if 'solofutbol:' in r['fonte_id']]
por = defaultdict(list)
for r in R:
    if not r['rodada'].isdigit(): continue
    for c in (r['mandante'], r['visitante']): por[(r['temporada'], r['fase'], c)].append((int(r['rodada']), r['data'], r['id']))
sus = set()
for k, js in por.items():
    js.sort()
    for i, (rd, d, pid) in enumerate(js):
        # data anterior à de um jogo de rodada menor (por 2+ rodadas) -> suspeito
        for rd2, d2, pid2 in js[:i]:
            if rd - rd2 >= 2 and d < d2: sus.add((k[0], k[1], pid, rd, d, 'antes de', pid2, rd2, d2))
for s in sorted(sus): print(s)
print(len(sus))
