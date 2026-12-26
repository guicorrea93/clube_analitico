"""Wikitext da Wikipédia russa (API parse), com cache."""
import json, urllib.parse, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import baixar
def wikitext(pref, titulo, lang='ru'):
    q = urllib.parse.quote(titulo, safe='')
    if len(q) > 180:  # nomes longos: o fim vira um hash (evita colisão no cache)
        import hashlib
        q = q[:120] + '_' + hashlib.md5(titulo.encode('utf-8')).hexdigest()
    nome = 'wiki%s_%s.json' % (lang, q)
    url = 'https://%s.wikipedia.org/w/api.php?action=parse&page=%s&prop=wikitext&redirects=1&format=json' % (lang, urllib.parse.quote(titulo))
    b = baixar(pref, nome, url)
    if not b: return None
    d = json.loads(b.decode('utf-8'))
    if 'error' in d: return None
    return d['parse']['wikitext']['*']
if __name__ == '__main__':
    t = wikitext(sys.argv[1], sys.argv[2]); sys.stdout.reconfigure(encoding='utf-8'); print(t[:int(sys.argv[3]) if len(sys.argv)>3 else 3000] if t else None)
