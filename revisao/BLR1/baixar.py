"""Revisão BLR1: baixa páginas com cache em data/cache/revisao/BLR1/ (1 pedido a cada 2,5 s; 429 = esperar 45 s).
Uso (raiz): python -I revisao/BLR1/baixar.py <nome_arquivo> <url> [<nome> <url> ...]
Também importável: baixar(nome, url) -> texto."""
import os, sys, time, urllib.request, urllib.error
C = 'data/cache/revisao/BLR1'
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
_ult = [0.0]


def baixar(nome, url, minimo=500):
    arq = os.path.join(C, nome)
    if os.path.exists(arq) and os.path.getsize(arq) > minimo:
        return open(arq, encoding='utf-8').read()
    for t in range(4):
        espera = 2.5 - (time.time() - _ult[0])
        if espera > 0:
            time.sleep(espera)
        _ult[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en,ru;q=0.8'})
            raw = urllib.request.urlopen(req, timeout=60).read()
            try:
                txt = raw.decode('utf-8')
            except UnicodeDecodeError:
                txt = raw.decode('latin-1')
            open(arq, 'w', encoding='utf-8').write(txt)
            return txt
        except urllib.error.HTTPError as e:
            print('erro', e.code, url, file=sys.stderr, flush=True)
            if e.code in (429, 503):
                time.sleep(45)
                continue
            if e.code in (403, 404):
                return None
        except Exception as e:
            print('erro', e, url, file=sys.stderr, flush=True)
            time.sleep(10)
    return None


if __name__ == '__main__':
    a = sys.argv[1:]
    for n, u in zip(a[::2], a[1::2]):
        t = baixar(n, u)
        print(n, len(t) if t else None)
