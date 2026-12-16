"""Revisão CRO1: baixa a introdução (extracts) de artigos de clubes na Wikipédia en e hr. Cache data/cache/revisao/CRO1/clube_<lang>_<titulo>.json
Uso (raiz): python -I revisao/CRO1/baixar_clubes.py"""
import json, os, sys, time, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/CRO1'
ARTS = [('en', 'NK Međimurje'), ('en', 'NK Čakovec'), ('hr', 'NK Međimurje Čakovec'), ('en', 'NK Istra 1961'), ('en', 'NK Istra'),
        ('en', 'HNK Gorica'), ('en', 'NK Radnik Velika Gorica'), ('en', 'NK Varaždin (1931–2015)'), ('en', 'NK Varaždin (2012)'),
        ('en', 'HNK Vukovar 1991'), ('en', "HNK Vukovar '91"), ('en', 'NK Mladost 127'), ('en', 'NK Karlovac 1919'), ('en', 'HNK Šibenik'),
        ('en', 'NK Croatia Sesvete'), ('en', 'NK Primorac 1929'), ('en', 'NK Pomorac 1921'), ('en', 'HNK Orijent 1919'), ('en', 'NK Zagreb'),
        ('en', 'NK Inter Zaprešić'), ('en', 'NK Kamen Ingrad'), ('en', 'NK Dubrovnik'), ('en', 'GOŠK Dubrovnik'), ('en', 'HNK Segesta'), ('en', 'NK Marsonia')]
for lang, tit in ARTS:
    arq = f"{C}/clube_{lang}_{tit.replace(' ', '_').replace('/', '-')}.json"
    if os.path.exists(arq):
        continue
    url = f'https://{lang}.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'prop': 'extracts', 'exintro': 1, 'explaintext': 1, 'redirects': 1, 'titles': tit, 'format': 'json'})
    for k in range(3):
        time.sleep(3)
        try:
            open(arq, 'wb').write(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}), timeout=60).read())
            break
        except Exception as e:
            print(tit, e); time.sleep(60)
for lang, tit in ARTS:
    arq = f"{C}/clube_{lang}_{tit.replace(' ', '_').replace('/', '-')}.json"
    d = json.load(open(arq, encoding='utf-8'))
    for p in d['query']['pages'].values():
        print(f"### {lang} {tit} -> {p.get('title')}: {p.get('extract', 'SEM ARTIGO')[:700]}\n")
