"""Revisão BOT1: baixa (em lote, API da Wikipédia) os artigos de temporada da liga de Botswana em inglês
("2014–15 Botswana Premier League") e francês ("Championnat du Botswana de football 2014-2015"), 1980 a 2025/26.
Cache data/cache/revisao/BOT1/wiki_<lingua>_lote<i>.json. Uso (raiz): python -I revisao/BOT1/baixar_wiki.py"""
import json, sys, urllib.parse
sys.path.insert(0, 'revisao/BOT1')
from baixar import pegar

anos = list(range(1980, 2026))
en = []
fr = []
for a in anos:
    en += [f'{a}–{str(a+1)[-2:]} Botswana Premier League', f'{a} Botswana Premier League']
    fr += [f'Championnat du Botswana de football {a}-{a+1}', f'Championnat du Botswana de football {a}']
for lingua, tit in (('en', en), ('fr', fr)):
    for i in range(0, len(tit), 50):
        q = urllib.parse.urlencode({'action': 'query', 'prop': 'revisions', 'rvprop': 'content', 'rvslots': 'main',
                                    'titles': '|'.join(tit[i:i+50]), 'redirects': 1, 'format': 'json', 'formatversion': 2})
        d = pegar(f'https://{lingua}.wikipedia.org/w/api.php?{q}', f'wiki_{lingua}_lote{i//50}.json')
        j = json.loads(d)
        ok = [p['title'] for p in j['query']['pages'] if not p.get('missing')]
        print(lingua, i, len(ok), ok)
