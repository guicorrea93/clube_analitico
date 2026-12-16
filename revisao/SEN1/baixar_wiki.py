"""Revisão SEN1: baixa artigos da Wikipédia (wikitexto pela API) para data/cache/revisao/SEN1/<lang>_<titulo>.json.
Uso (raiz): python -I revisao/SEN1/baixar_wiki.py <lang> "<título 1>" "<título 2>" ..."""
import sys, json, urllib.parse
sys.path.insert(0, 'revisao/SEN1')
sys.stdout.reconfigure(encoding='utf-8')
from baixar import pegar
lang = sys.argv[1]
for t in sys.argv[2:]:
    nome = lang + '_' + ''.join(c if c.isalnum() else '_' for c in t)[:90] + '.json'
    u = f'https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(t)}&prop=wikitext&format=json&redirects=1'
    d = pegar(u, nome)
    try:
        j = json.loads(d)
        print(t, '->', j['parse']['title'], len(j['parse']['wikitext']['*']))
    except Exception as e:
        print(t, 'FALHOU', (d or b'')[:120])
