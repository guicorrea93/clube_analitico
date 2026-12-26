"""Revisão KAZ1/GEO1: download educado com cache (1 pedido a cada 2 s, UA próprio, 429 -> 45 s).
Uso (raiz): python -I revisao/KAZ1/baixar.py <PREFIXO> <nome_arquivo> <url>   (ou importar baixar())"""
import os, sys, time, urllib.request, urllib.error
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
_ult = [0.0]


def baixar(prefixo, nome, url, binario=False):
    pasta = f'data/cache/revisao/{prefixo}'
    os.makedirs(pasta, exist_ok=True)
    cam = os.path.join(pasta, nome)
    if os.path.exists(cam) and os.path.getsize(cam) > 0:
        return open(cam, 'rb').read() if binario else open(cam, encoding='utf-8', errors='replace').read()
    for tent in range(4):
        esp = 2.0 - (time.time() - _ult[0])
        if esp > 0:
            time.sleep(esp)
        _ult[0] = time.time()
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en,ru;q=0.8'})
        try:
            dados = urllib.request.urlopen(req, timeout=60).read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45)
                continue
            if e.code == 404:
                dados = b''
                break
            raise
    else:
        raise RuntimeError('429 persistente: ' + url)
    open(cam, 'wb').write(dados)
    return dados if binario else dados.decode('utf-8', errors='replace')


if __name__ == '__main__':
    t = baixar(sys.argv[1], sys.argv[2], sys.argv[3])
    print(len(t))
