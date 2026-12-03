"""Datas com o ano trocado em temporadas que começam no fim do ano anterior: (a) jogos de nov/dez com o ano da
edição quando a edição também tem jogos em jan-mar (deviam ser do ano anterior); (b) jogos de jan-jul com o ano
anterior ao da edição. Uso: python -I revisao/BRC/datas_ano.py"""
import sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from base import pacote, SLUGS
tot = collections.Counter()
for s in SLUGS:
    pt = pacote(s, 'partidas.csv')
    por = collections.defaultdict(list)
    for p in pt:
        if p['data']:
            por[p['temporada']].append(p)
    for t, ps in sorted(por.items()):
        a = int(t[:4])
        jan = any(p['data'][:4] == t[:4] and p['data'][5:7] <= '03' for p in ps)
        ruim_a = [p for p in ps if jan and p['data'][:4] == t[:4] and p['data'][5:7] >= '10']
        ruim_b = [p for p in ps if p['data'][:4] == str(a - 1) and p['data'][5:7] <= '07']
        if ruim_a or ruim_b:
            tot[s] += len(ruim_a) + len(ruim_b)
            print(s, t, 'nov/dez com o ano da edição:', len(ruim_a), (ruim_a[0]['data'], ruim_a[0]['mandante'], ruim_a[0]['visitante'], ruim_a[0]['fonte']) if ruim_a else '',
                  '| jan-jul com o ano anterior:', len(ruim_b), (ruim_b[0]['data'], ruim_b[0]['mandante'], ruim_b[0]['visitante'], ruim_b[0]['fonte']) if ruim_b else '')
print(dict(tot))
