"""Revisão SWE1: baixa as páginas "Fotbollsallsvenskan <temporada>" da Wikipédia sueca (HTML da página /wiki/, com as
predefinições Poängtabell/Resultattabell expandidas). Uso (raiz): python -I revisao/SWE1/baixar_svwiki.py
Cache: data/cache/revisao/SWE1/svwiki_html_<temporada>.json (API, primeiras) ou svwiki_page_<temporada>.html"""
import os, sys, urllib.parse
sys.path.insert(0, 'revisao/SWE1')
from baixar import baixar, C
sys.stdout.reconfigure(encoding='utf-8')
temps = [f'{a}/{a+1}' for a in range(1924, 1958)] + [str(a) for a in range(1959, 2027)]
for t in temps:
    tt = t.replace('/', '-')
    if os.path.exists(f'{C}/svwiki_html_{tt}.json'):
        continue
    url = 'https://sv.wikipedia.org/wiki/' + urllib.parse.quote(f'Fotbollsallsvenskan_{t}')
    r = baixar(f"svwiki_page_{tt}.html", url, minimo=5000)
    print(t, len(r) if r else None, flush=True)
