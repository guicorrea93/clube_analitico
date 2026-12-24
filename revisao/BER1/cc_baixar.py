"""Revisão SKN1/BER1/BRB1 (24/12/2026): baixa páginas para data/cache/revisao/<PREFIXO>/ (1 pedido a cada 2 s, cache, 429
espera 45 s). Uso (raiz): python -I revisao/SKN1/baixar.py <PREFIXO> <nome_arquivo> <url>"""
import os, sys, time, urllib.request, urllib.error
P, nome, url = sys.argv[1], sys.argv[2], sys.argv[3]
d = f'data/cache/revisao/{P}/'
os.makedirs(d, exist_ok=True)
f = d + nome
if os.path.exists(f) and os.path.getsize(f) > 0:
    print('cache', f); sys.exit()
for tent in range(3):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'})
        b = urllib.request.urlopen(req, timeout=60).read()
        open(f, 'wb').write(b); print('ok', f, len(b)); break
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, url)
        if e.code == 429:
            time.sleep(45); continue
        break
    except Exception as e:
        print('erro', e, url); time.sleep(5)
time.sleep(2)
