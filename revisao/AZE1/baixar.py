"""Revisão ARM1/AZE1/MDA1 (25/12/2026): baixador educado com cache (1 pedido a cada 2 s, 429 -> espera 45 s).
Uso (raiz): python -I revisao/ARM1/baixar.py <PREFIXO> <arquivo_no_cache> <url> [<arquivo> <url> ...]
Grava em data/cache/revisao/<PREFIXO>/<arquivo>; nunca baixa de novo o que já tem."""
import os, sys, time, urllib.request, urllib.error

UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
_ult = [0.0]


def baixar(prefixo, nome, url):
    d = f'data/cache/revisao/{prefixo}/'
    os.makedirs(d, exist_ok=True)
    cam = d + nome
    if os.path.exists(cam) and os.path.getsize(cam) > 0:
        return cam
    for tent in range(4):
        espera = 2 - (time.time() - _ult[0])
        if espera > 0:
            time.sleep(espera)
        _ult[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en'})
            with urllib.request.urlopen(req, timeout=60) as r:
                dados = r.read()
            open(cam, 'wb').write(dados)
            return cam
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45)
                continue
            print('ERRO', e.code, url, file=sys.stderr)
            return None
        except Exception as e:
            print('ERRO', e, url, file=sys.stderr)
            time.sleep(5)
    return None


if __name__ == '__main__':
    a = sys.argv[1:]
    pre = a[0]
    for i in range(1, len(a), 2):
        print(baixar(pre, a[i], a[i + 1]))
