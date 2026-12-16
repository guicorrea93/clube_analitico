"""Revisão CIV1: baixa da Wikipédia fr (API, wikitexto) os artigos "Championnat de Côte d'Ivoire de football <ano>"
ligados no palmarès. Cache em data/cache/revisao/CIV1/fr_<rotulo>.json. Uso (raiz): python -I revisao/CIV1/baixar_frwiki.py"""
import json, re, sys, urllib.parse
sys.path.insert(0, 'revisao/CIV1')
from baixar import pegar

t = json.load(open('data/cache/revisao/CIV1/fr_championnat.json', encoding='utf-8'))['parse']['wikitext']
rot = sorted(set(re.findall(r"\[\[Championnat de Côte d'Ivoire de football ([\d-]+)\|", t)))
print(len(rot), rot)
for r in rot:
    pag = "Championnat de Côte d'Ivoire de football " + r
    url = ('https://fr.wikipedia.org/w/api.php?action=parse&format=json&formatversion=2&prop=wikitext&redirects=1&page='
           + urllib.parse.quote(pag.replace(' ', '_')))
    d = pegar(url, f'fr_{r}.json')
    try:
        j = json.loads(d)
        print(r, len(j['parse']['wikitext']) if 'parse' in j else j.get('error', {}).get('code'))
    except Exception as e:
        print(r, 'erro', e)
