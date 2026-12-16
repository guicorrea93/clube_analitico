"""Revisão LBY1: baixa da Wikipédia fr (API, wikitexto) os artigos "Championnat de Libye de football <temporada>" ligados
no palmarès do artigo da liga (data/cache/revisao/LBY1/fr_liga.json). Cache: data/cache/revisao/LBY1/fr_<título>.json.
Uso (raiz): python -I revisao/LBY1/baixar_frwiki.py"""
import json, re, sys, urllib.parse
sys.path.insert(0, 'revisao/LBY1')
from baixar import pegar
w = json.load(open('data/cache/revisao/LBY1/fr_liga.json', encoding='utf-8'))['parse']['wikitext']
tit = sorted(set(re.findall(r'\[\[(Championnat de Libye de football \d{4}(?:-\d{4})?)\|', w)))
for t in tit:
    u = 'https://fr.wikipedia.org/w/api.php?action=parse&page=' + urllib.parse.quote(t.replace(' ', '_')) + \
        '&prop=wikitext&format=json&formatversion=2&redirects=1'
    d = pegar(u, 'fr_' + t.replace(' ', '_') + '.json')
    ok = d and b'"error"' not in d[:200]
    print(t, len(d) if d else None, 'ok' if ok else 'sem artigo', flush=True)
