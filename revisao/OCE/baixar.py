"""Download educado com cache para a revisão OCE.
Uso: python -I revisao/OCE/baixar.py <nome_no_cache> <url>
     python -I revisao/OCE/baixar.py wiki <lang> <titulo>   (wikitexto pela API)"""
import sys, os, time, urllib.request, urllib.parse, json

CACHE = os.path.join('data', 'cache', 'revisao', 'OCE')
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
_ultimo = [0.0]


def pegar(nome, url, tentativas=4):
    caminho = os.path.join(CACHE, nome)
    if os.path.exists(caminho) and os.path.getsize(caminho) > 0:
        return open(caminho, encoding='utf-8', errors='replace').read()
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    for t in range(tentativas):
        espera = 2.2 - (time.time() - _ultimo[0])
        if espera > 0:
            time.sleep(espera)
        _ultimo[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                dados = r.read()
            txt = dados.decode('utf-8', errors='replace')
            if 'charset=iso-8859-1' in txt[:2000].lower() or 'charset=windows-1252' in txt[:2000].lower():
                txt = dados.decode('latin-1')
            open(caminho, 'w', encoding='utf-8').write(txt)
            return txt
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45)
                continue
            if e.code == 404:
                return None
            print('erro', e.code, url, file=sys.stderr)
            return None
        except Exception as e:
            print('erro', e, url, file=sys.stderr)
            time.sleep(5)
    return None


def wiki(lang, titulo):
    nome = f'wiki-{lang}/' + titulo.replace('/', '_').replace(' ', '_') + '.txt'
    url = f'https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(titulo)}&prop=wikitext&format=json&redirects=1'
    caminho = os.path.join(CACHE, nome)
    if os.path.exists(caminho):
        return open(caminho, encoding='utf-8').read()
    j = pegar(nome + '.json', url)
    if not j:
        return None
    try:
        d = json.loads(j)
        txt = d['parse']['wikitext']['*']
    except Exception:
        return None
    open(caminho, 'w', encoding='utf-8').write(txt)
    return txt


if __name__ == '__main__':
    if sys.argv[1] == 'wiki':
        t = wiki(sys.argv[2], ' '.join(sys.argv[3:]))
        print('ok' if t else 'falhou', len(t or ''))
    else:
        t = pegar(sys.argv[1], sys.argv[2])
        print('ok' if t else 'falhou', len(t or ''))
