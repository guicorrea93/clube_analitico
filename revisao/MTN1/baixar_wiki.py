"""Revisão MTN1 (cópia de revisao/GUI1): baixa o wikitexto de páginas da Wikipédia (API parse) para data/cache/revisao/MTN1/.
Uso (raiz): python -I revisao/MTN1/baixar_frwiki.py <lingua> "<título>" [<título> ...]"""
import json, sys, urllib.parse
sys.path.insert(0, 'revisao/MTN1')
from baixar import pegar
sys.stdout.reconfigure(encoding='utf-8')
lg = sys.argv[1]
for tit in sys.argv[2:]:
    url = f'https://{lg}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(tit)}&prop=wikitext&format=json&redirects=1'
    nome = f'{lg}_' + tit.replace(' ', '_').replace('/', '_').replace("'", '') + '.json'
    d = pegar(url, nome)
    if not d:
        print(tit, 'falhou'); continue
    j = json.loads(d)
    if 'error' in j:
        print(tit, 'ERRO', j['error'].get('code')); continue
    print(tit, '->', j['parse']['title'], len(j['parse']['wikitext']['*']))
