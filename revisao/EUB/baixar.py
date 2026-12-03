"""Baixa páginas com cache em data/cache/revisao/EUB/ (1 pedido a cada 2 s, trata 429).
Uso: python -I revisao/EUB/baixar.py <url> [<url>...]  -> imprime o caminho do cache de cada uma."""
import hashlib, os, re, sys, time, urllib.request, urllib.error, urllib.parse

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
CACHE = os.path.join(RAIZ, 'data', 'cache', 'revisao', 'EUB')
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
_ult = [0.0]


def nome(url):
    base = re.sub(r'[^A-Za-z0-9._-]+', '_', urllib.parse.unquote(url.split('://', 1)[-1]))[:150]
    return base + '_' + hashlib.md5(url.encode()).hexdigest()[:8]


def baixar(url, forcar=False, tentativas=4):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, nome(url))
    if os.path.exists(p) and not forcar:
        return p
    for i in range(tentativas):
        espera = 2.1 - (time.time() - _ult[0])
        if espera > 0:
            time.sleep(espera)
        _ult[0] = time.time()
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en'})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                dados = r.read()
            with open(p, 'wb') as f:
                f.write(dados)
            return p
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45)
                continue
            sys.stderr.write(f'HTTP {e.code} {url}\n')
            return None
        except Exception as e:
            sys.stderr.write(f'erro {e} {url}\n')
            time.sleep(5)
    return None


def texto(url, enc=None):
    p = baixar(url)
    if not p:
        return None
    b = open(p, 'rb').read()
    if b[:2] in (b'\xff\xfe', b'\xfe\xff'):
        return b.decode('utf-16')
    for e in ([enc] if enc else []) + ['utf-8', 'cp1252', 'latin-1']:
        try:
            return b.decode(e)
        except Exception:
            pass
    return b.decode('latin-1')


def wiki(lang, titulo):
    """wikitexto pela API (parse)."""
    import json
    url = f'https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(titulo)}&prop=wikitext&format=json&redirects=1'
    t = texto(url)
    if not t:
        return None
    j = json.loads(t)
    if 'error' in j:
        return None
    return j['parse']['wikitext']['*']


if __name__ == '__main__':
    for u in sys.argv[1:]:
        print(baixar(u))
