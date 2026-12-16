"""Revisão ZAM1 (cópia de revisao/LBY1/baixar.py): download educado (cache em data/cache/revisao/ZAM1/, 1 pedido a cada 2 s, 429 = espera).
Uso (raiz): python -I revisao/ZAM1/baixar.py <url> <nome_no_cache>   (ou importe pegar())."""
import os, sys, time, urllib.request, urllib.error

CACHE = 'data/cache/revisao/ZAM1/'
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
_ult = [0.0]


def pegar(url, nome, ua=UA):
    os.makedirs(CACHE, exist_ok=True)
    dest = CACHE + nome
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return open(dest, 'rb').read()
    for tent in range(4):
        esp = 2.1 - (time.time() - _ult[0])
        if esp > 0:
            time.sleep(esp)
        _ult[0] = time.time()
        req = urllib.request.Request(url, headers={'User-Agent': ua, 'Accept-Language': 'fr,en;q=0.8,ar;q=0.5'})
        try:
            dados = urllib.request.urlopen(req, timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45)
                continue
            print('HTTP', e.code, url, file=sys.stderr)
            return None
        except Exception as e:  # noqa
            print('erro', e, url, file=sys.stderr)
            time.sleep(5)
            continue
        open(dest, 'wb').write(dados)
        return dados
    return None


if __name__ == '__main__':
    d = pegar(sys.argv[1], sys.argv[2])
    print(len(d) if d else 'falhou')
