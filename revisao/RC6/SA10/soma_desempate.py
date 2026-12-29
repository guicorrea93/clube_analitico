"""RC5-137/BOL2-002: classificação que conta os jogos das fases 'Desempate' (mesma conta do revisao/RC6/SA4/regressoes.py).
python soma_desempate.py <dir> slug..."""
import csv, sys, os, collections
D = sys.argv[1]
for s in sys.argv[2:]:
    pa = list(csv.DictReader(open(os.path.join(D, s, 'partidas.csv'), encoding='utf-8')))
    cl = list(csv.DictReader(open(os.path.join(D, s, 'classificacao_final.csv'), encoding='utf-8')))
    jt, js = collections.Counter(), collections.Counter()
    for p in pa:
        for c in (p['mandante'], p['visitante']):
            jt[(p['temporada'], c)] += 1
            if not p['fase'].startswith('Desempate'):
                js[(p['temporada'], c)] += 1
    n = []
    for c in cl:
        k = (c['temporada'], c['clube'])
        try: j = int(c['jogos'] or -1)
        except ValueError: continue
        if jt[k] != js[k] and j == jt[k] and j != js[k]:
            n.append(f"{k[0]} {k[1]} J={j} (sem desempate {js[k]})")
    print(s, len(n), n[:8])
