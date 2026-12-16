"""Revisão THA1: baixa da Wikipédia em tailandês (API, wikitext) os artigos dos clubes e das temporadas que a coleta não
usou. Cache data/cache/revisao/THA1/<lang>wiki_<md5 do nome>.json. Uso (raiz): python -I revisao/THA1/baixar_thwiki.py <página>..."""
import sys, json, urllib.parse, hashlib
sys.path.insert(0, 'revisao/THA1')
from baixar import pegar
sys.stdout.reconfigure(encoding='utf-8')


def wikitext(pg, lang='th'):
    nome = f'{lang}wiki_' + hashlib.md5(pg.encode('utf-8')).hexdigest()[:16] + '.json'   # nome curto e único (o prefixo cortado colidia)
    d = pegar(f'https://{lang}.wikipedia.org/w/api.php?action=parse&page=' + urllib.parse.quote(pg) +
              '&prop=wikitext&format=json&redirects=1', nome)
    if not d:
        return None, None
    j = json.loads(d)
    if 'parse' not in j:
        return None, None
    return j['parse']['title'], j['parse']['wikitext']['*']


if __name__ == '__main__':
    for pg in sys.argv[1:]:
        t, w = wikitext(pg)
        print(pg, '->', t, len(w) if w else None)
