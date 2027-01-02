"""Revisão AS24 (02/01/2027): baixa o wikitext de uma página da Wikipédia (API) para data/cache/revisao/<P>/, com 2 s
entre pedidos e sem baixar de novo. Uso: python -I revisao/<P>/wiki.py <P> <lang> <título> | busca: <P> <lang> ?<termos>"""
import json, sys, time, urllib.parse, urllib.request
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
P, L, T = sys.argv[1], sys.argv[2], sys.argv[3]
UA = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}
C = Path(f'data/cache/revisao/{P}'); C.mkdir(parents=True, exist_ok=True)
def get(url):
    time.sleep(2); return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read())
if T.startswith('?'):
    r = get(f'https://{L}.wikipedia.org/w/api.php?action=query&list=search&srlimit=15&format=json&srsearch=' + urllib.parse.quote(T[1:]))
    for x in r['query']['search']: print(x['title'])
else:
    f = C / f"wiki_{L}_{T.replace('/', '_').replace(' ', '_')[:80]}.txt"
    if not f.exists():
        r = get(f'https://{L}.wikipedia.org/w/api.php?action=parse&prop=wikitext&format=json&redirects=1&page=' + urllib.parse.quote(T))
        f.write_text(r.get('parse', {}).get('wikitext', {}).get('*', 'ERRO ' + json.dumps(r)[:300]), encoding='utf-8')
    print(f)
