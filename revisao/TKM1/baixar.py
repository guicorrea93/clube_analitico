"""Revisão TKM1/BHR1 (30/12/2026): baixa páginas para o cache da revisão, educado (2 s entre pedidos, 429 = 45 s).
Uso (raiz): python -I revisao/TKM1/baixar.py <PREFIXO> <nome_no_cache> <url> [<nome> <url> ...]
Não baixa de novo o que já está no cache."""
import os, sys, time, urllib.request, urllib.error

PREF = sys.argv[1]
CACHE = os.path.join('data', 'cache', 'revisao', PREF)
os.makedirs(CACHE, exist_ok=True)
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
pares = sys.argv[2:]
for nome, url in zip(pares[::2], pares[1::2]):
    dest = os.path.join(CACHE, nome)
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        print('cache', nome)
        continue
    for tent in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en,ru;q=0.8'})
            with urllib.request.urlopen(req, timeout=60) as r:
                dados = r.read()
            open(dest, 'wb').write(dados)
            print('ok', nome, len(dados))
            break
        except urllib.error.HTTPError as e:
            print('HTTP', e.code, nome)
            if e.code == 429:
                time.sleep(45)
                continue
            break
        except Exception as e:
            print('erro', nome, e)
            time.sleep(5)
    time.sleep(2)
