"""Revisão UZB1: baixa wikitext da Wikipédia (ru/uz/en/de...) pela API, com cache em data/cache/revisao/UZB1/wiki/.
Uso (raiz): python -I revisao/UZB1/baixar_wiki.py <lang> <título> [<título>...]"""
import hashlib, json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import pegar

sys.stdout.reconfigure(encoding='utf-8')


def wikitext(lang, titulo):
    nome = 'wiki/%s_%s.json' % (lang, hashlib.md5(titulo.encode('utf-8')).hexdigest()[:16])
    os.makedirs('data/cache/revisao/UZB1/wiki', exist_ok=True)
    url = 'https://%s.wikipedia.org/w/api.php?action=parse&page=%s&prop=wikitext&redirects=1&format=json' % (
        lang, urllib.parse.quote(titulo))
    d = pegar(url, nome)
    if not d:
        return None
    j = json.loads(d)
    if 'error' in j:
        return None
    return j['parse']['wikitext']['*']


if __name__ == '__main__':
    lang = sys.argv[1]
    for t in sys.argv[2:]:
        w = wikitext(lang, t)
        print(t, len(w) if w else 'FALHOU')
