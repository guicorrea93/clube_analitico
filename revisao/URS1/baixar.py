"""Baixa páginas para a revisão URS1/RUS1 (cache em data/cache/revisao/<P>/). Uso: python -I baixar.py <P> <nome_arquivo> <url>"""
import sys, os, time, urllib.request, urllib.error
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'cache', 'revisao')
_ult = [0.0]
def baixar(pref, nome, url, tent=4):
    d = os.path.join(RAIZ, pref); os.makedirs(d, exist_ok=True)
    f = os.path.join(d, nome)
    if os.path.exists(f) and os.path.getsize(f) > 0:
        return open(f, 'rb').read()
    for i in range(tent):
        espera = 2.0 - (time.time() - _ult[0])
        if espera > 0: time.sleep(espera)
        _ult[0] = time.time()
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60)
            b = r.read()
            open(f, 'wb').write(b)
            return b
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45); continue
            if e.code == 404:
                open(f, 'wb').write(b''); return b''
            print('HTTP', e.code, url, file=sys.stderr)
            if i == tent - 1: return None
            time.sleep(5)
        except Exception as e:
            print('ERRO', e, url, file=sys.stderr); time.sleep(5)
    return None
if __name__ == '__main__':
    b = baixar(sys.argv[1], sys.argv[2], sys.argv[3]); print(len(b or b''))
