"""Rebaixados do pacote: (a) rebaixado em Y que joga Y+1; (b) clube que some de Y para Y+1 sem estar marcado como
rebaixado (de 1990 em diante, edições seguidas com jogos); (c) número de rebaixados por edição.
Uso (raiz): python -I revisao/BRES1/rebaixados.py <slug>"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import pacote

SLUG = sys.argv[1]
cf = collections.defaultdict(dict)
for r in pacote(SLUG, 'classificacao_final.csv'):
    cf[r['temporada']][r['clube']] = r['situacao']
anos = sorted(cf)
for a, b in zip(anos, anos[1:]):
    if int(b) != int(a) + 1:
        continue
    reb = {c for c, s in cf[a].items() if s == 'rebaixado'}
    volta = reb & set(cf[b])
    some = set(cf[a]) - set(cf[b]) - reb
    print('%s\trebaixados %d: %s%s%s' % (a, len(reb), ', '.join(sorted(reb)) or '-',
          ('\t<< joga %s: %s' % (b, ', '.join(sorted(volta)))) if volta else '',
          ('\tsomem em %s sem rebaixamento: %s' % (b, ', '.join(sorted(some)))) if some and int(a) >= 1990 else ''))
