"""Revisão KAZ1/GEO1: baixa (API, wikitext) as páginas de temporada da Wikipédia em russo.
Uso (raiz): python -I revisao/KAZ1/baixar_ruwiki.py kaz-1|geo-1"""
import csv, json, sys, urllib.parse
sys.path.insert(0, 'revisao/KAZ1')
from baixar import baixar
slug = sys.argv[1]
pref = {'kaz-1': 'KAZ1', 'geo-1': 'GEO1'}[slug]
base = {'kaz-1': 'Чемпионат Казахстана по футболу ', 'geo-1': 'Чемпионат Грузии по футболу '}[slug]
for e in csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8')):
    t = e['temporada']
    if '/' in t:
        a, b = t.split('/')
        rot = f"{a}/{int(a[:2] + b) if len(b) == 2 else b}"
        rot = f"{a}/{a[:2]}{b}" if len(b) == 2 else t
        if rot.endswith('/1900'):
            rot = f"{a}/2000"
    else:
        rot = t
    if rot == '1999/1900':
        rot = '1999/2000'
    nome = f"ruwiki_{t.replace('/', '-')}.json"
    url = 'https://ru.wikipedia.org/w/api.php?action=parse&redirects=1&page=' + urllib.parse.quote(base + rot) + '&prop=wikitext&format=json&formatversion=2'
    s = baixar(pref, nome, url)
    ok = 'parse' in json.loads(s) if s else False
    print(t, rot, len(s), ok, flush=True)
