"""Possíveis jogos em dobro: na mesma edição, o mesmo confronto (mesmo mando) com o mesmo placar, em que um veio do
ogol e outro da RSSSF, ou os dois na mesma data. Uso: python -I revisao/BRC/duplos.py"""
import sys, os, collections, datetime
sys.path.insert(0, os.path.dirname(__file__))
from base import pacote, SLUGS
sys.stdout.reconfigure(encoding='utf-8')
tot = collections.Counter()
for s in SLUGS:
    pt = pacote(s, 'partidas.csv')
    g = collections.defaultdict(list)
    for p in pt:
        if p['gols_mandante'] != '':
            g[(p['temporada'], p['mandante'], p['visitante'], p['gols_mandante'], p['gols_visitante'])].append(p)
    for k, v in sorted(g.items()):
        if len(v) > 1:
            fontes = {p['fonte'] for p in v}
            datas = {p['data'] for p in v}
            if len(fontes) > 1 or len(datas) < len(v):
                tot[s] += len(v) - 1
                print(s, k[0], '%s %s x %s %s' % (k[1], k[3], k[4], k[2]), ' | '.join('%s %s %s' % (p['fase'], p['data'], p['fonte']) for p in v))
print(dict(tot))
