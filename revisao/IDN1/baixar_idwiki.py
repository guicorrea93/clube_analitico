"""Revisão IDN1 (30/12/2026): baixa os artigos das temporadas na Wikipédia em indonésio (títulos pelos langlinks da en)."""
import json, sys, urllib.parse
sys.path.insert(0, 'revisao/IDN1'); sys.stdout.reconfigure(encoding='utf-8')
from baixar import baixar
d = json.load(open('data/cache/revisao/IDN1/en_langlinks_id.json', encoding='utf-8'))
for p in d['query']['pages']:
    for l in p.get('langlinks', []):
        t = l['title']; n = 'idw_' + t.replace(' ', '_').replace('–', '-').replace('/', '_') + '.json'
        print(n, baixar(n, 'https://id.wikipedia.org/w/api.php?action=parse&prop=wikitext&format=json&formatversion=2&redirects=1&page=' + urllib.parse.quote(t)))
