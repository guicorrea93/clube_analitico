"""Download educado da revisão CCC: 1 pedido a cada 2,5 s, cache em data/cache/revisao/CCC, 429 -> espera.
Uso: python -I revisao/CCC/baixar.py <url> [<nome>]  (imprime o caminho do arquivo)"""
import sys, time, re, urllib.request, urllib.error, urllib.parse, hashlib
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
CACHE = RAIZ / 'data/cache/revisao/CCC'
UA = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal; revisao CCC)'}
_ult = [0.0]
def nome_de(url):
    n = re.sub(r'[^A-Za-z0-9._-]+', '_', url.split('://',1)[-1])[:150]
    return n + '_' + hashlib.md5(url.encode()).hexdigest()[:6]
def pegar(url, nome=None):
    dest = CACHE / (nome or nome_de(url))
    if dest.exists():
        return dest
    for t in range(6):
        falta = 2.5 - (time.time() - _ult[0])
        if falta > 0: time.sleep(falta)
        _ult[0] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(url, safe=':/?&=%#+,;@'), headers=UA), timeout=45) as r:
                d = r.read()
            break
        except urllib.error.HTTPError as e:
            if e.code in (404, 403): print('HTTP', e.code, url, file=sys.stderr); return None
            if e.code == 429: time.sleep(45)
            else: time.sleep(5*(t+1))
        except Exception as e:
            print('erro', e, file=sys.stderr); time.sleep(5*(t+1))
    else:
        return None
    CACHE.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(d)
    return dest
if __name__ == '__main__':
    for u in sys.argv[1:]:
        print(pegar(u))
