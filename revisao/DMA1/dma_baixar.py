"""Revisão DMA1 (24/12/2026; baseado em revisao/VIN1/baixar.py): baixa páginas com cache (data/cache/revisao/DMA1/<nome>),
1 pedido a cada 2,2 s, User-Agent da revisão, 429 = esperar 45 s; endereço com acento ou travessão é codificado.
Uso (raiz): python -I revisao/DMA1/dma_baixar.py <nome_arquivo> <url> [<nome> <url> ...]"""
import os, sys, time, urllib.error, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/DMA1'
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
os.makedirs(C, exist_ok=True)
args = sys.argv[1:]
for nome, url in zip(args[0::2], args[1::2]):
    arq = f'{C}/{nome}'
    if os.path.exists(arq) and os.path.getsize(arq) > 500:
        print(nome, 'cache', flush=True); continue
    url = urllib.parse.quote(url, safe=':/?&=%#+,;@!$*()~')
    for t in range(3):
        time.sleep(2.2)
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en;q=0.9'})
            b = urllib.request.urlopen(req, timeout=60).read()
            open(arq, 'wb').write(b)
            print(nome, 'ok', len(b), flush=True); break
        except urllib.error.HTTPError as e:
            print(nome, 'HTTP', e.code, flush=True)
            if e.code == 429:
                time.sleep(45); continue
            break
        except Exception as e:
            print(nome, 'erro', e, flush=True); time.sleep(10)
