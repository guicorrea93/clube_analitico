"""Revisão MTQ1 (24/12/2026, com acentos na URL; cópia de revisao/PUR1, que veio de revisao/GUY1 (que veio de DOM1)/baixar.py em 16/12/2026): baixa uma página com cache (data/cache/revisao/MTQ1/<nome>), 1 pedido a cada 2,5 s, trata 429.
Uso (raiz): python -I revisao/MTQ1/baixar.py <nome_arquivo> <url> [<nome> <url> ...]"""
import os, sys, time, urllib.request, urllib.error, urllib.parse
C = 'data/cache/revisao/MTQ1'
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
args = sys.argv[1:]
for nome, url in zip(args[0::2], args[1::2]):
    arq = f'{C}/{nome}'
    if os.path.exists(arq) and os.path.getsize(arq) > 500:
        print(nome, 'cache'); continue
    for t in range(3):
        time.sleep(2.5)
        try:
            url = urllib.parse.quote(url, safe=':/?&=%()#,+')   # MTQ1/GLP1: acentos na URL
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en;q=0.9'})
            b = urllib.request.urlopen(req, timeout=60).read()
            open(arq, 'wb').write(b)
            print(nome, 'ok', len(b), flush=True); break
        except urllib.error.HTTPError as e:
            print(nome, 'HTTP', e.code, flush=True)
            if e.code == 429: time.sleep(45); continue
            break
        except Exception as e:
            print(nome, 'erro', e, flush=True); time.sleep(10)
