"""Mostra cidade/sede/fundação dos artigos de clubes da Wikipédia pt baixados no cache do prefixo (infobox).
Uso (raiz): python -I revisao/BRES1/wiki_clubes.py <PREFIXO>"""
import glob, json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
for f in sorted(glob.glob(os.path.join(RAIZ, 'data', 'cache', 'revisao', sys.argv[1], 'pt.wikipedia*redirects_1_page_*'))):
    if 'Campeonato' in f:
        continue
    d = json.load(open(f, encoding='utf-8'))
    if 'error' in d:
        print(os.path.basename(f)[-70:], 'ERRO')
        continue
    t = d['parse']['wikitext']['*']
    campos = re.findall(r'\|\s*(cidade|sede|local|localização|fundação|fundado|estádio)\s*=([^\n]*)', t)
    print('==', d['parse']['title'], '|', ' ; '.join('%s=%s' % (a, b.strip()[:80]) for a, b in campos)[:400])
