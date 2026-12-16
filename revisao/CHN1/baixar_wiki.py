"""Revisão CHN1: wikitexto da Wikipédia zh (API parse, variante zh-hans não importa: wikitexto cru) dos artigos de temporada
da Jia-A (1994-2003: "<ano>年中国足球甲级A组联赛") e da Super League ("<ano>年中国足球超级联赛"), e das listas de campeões.
Cache data/cache/revisao/CHN1/zh_<nome>.json.  Uso (raiz): python -I revisao/CHN1/baixar_wiki.py [paginas...]"""
import json, sys, urllib.parse
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, 'revisao/CHN1')
from baixar import pegar

def wikitexto(pagina, lang='zh'):
    url = f'https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(pagina)}&prop=wikitext&format=json&redirects=1'
    d = pegar(url, f'{lang}_' + pagina.replace('/', '_').replace(' ', '_') + '.json')
    if not d:
        return None
    j = json.loads(d)
    if 'error' in j:
        return None
    return j['parse']['wikitext']['*']

if __name__ == '__main__':
    pags = sys.argv[1:] or (['中国足球超级联赛', '中国足球甲级A组联赛'] + [f'{a}年中国足球甲级A组联赛' for a in range(1994, 2004)]
                            + [f'{a}年中国足球超级联赛' for a in range(2004, 2027)])
    for p in pags:
        t = wikitexto(p)
        print(p, len(t) if t else None, flush=True)
