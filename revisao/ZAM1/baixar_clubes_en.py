"""Revisão ZAM1: introdução (extrato) dos artigos de clubes na Wikipédia en, para a identidade dos clubes.
Cache data/cache/revisao/ZAM1/en_clube_<titulo>.json. Uso (raiz): python -I revisao/ZAM1/baixar_clubes_en.py"""
import json, sys, urllib.parse
sys.path.insert(0, 'revisao/ZAM1')
from baixar import pegar
sys.stdout.reconfigure(encoding='utf-8')
TIT = ['Kabwe Warriors F.C.', 'Green Eagles F.C.', 'NAPSA Stars F.C.', 'City of Lusaka F.C.', 'Nkwazi F.C.', 'Konkola Blades F.C.',
       'Kalulushi Modern Stars F.C.', 'Nkana F.C.', 'Green Buffaloes F.C.', 'Roan United F.C.', 'Lusaka City Council F.C.',
       'Mufulira Blackpool F.C.', 'Ndola United F.C.', 'Profund Warriors F.C.', 'Zamsure F.C.', 'Forest Rangers F.C.',
       'Maestro United Zambia F.C.', 'Kabwe Youth Soccer Academy', 'Young Green Eagles F.C.', 'Chambishi F.C.']
for t in TIT:
    d = pegar('https://en.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1&redirects=1&format=json&titles=' + urllib.parse.quote(t),
              'en_clube_' + t.replace(' ', '_').replace('.', '') + '.json')
    j = json.loads(d)
    for p in j['query']['pages'].values():
        print('=====', t, '->', p.get('title'), 'FALTA' if 'missing' in p else '')
        print((p.get('extract') or '')[:1500])
