"""Revisão CRO1: baixa o arquivo oficial da liga (hnl.hr/povijest/rezultati-i-poretci/?sid=N, N=1 para 1992 ... 35 para
2025/26). Cache: data/cache/revisao/CRO1/hnlhr_<N>.html. 1 pedido a cada 3 s. Uso (raiz): python -I revisao/CRO1/baixar_hnl.py"""
import os, sys, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/CRO1'
for n in range(1, 36):
    arq = f'{C}/hnlhr_{n}.html'
    if os.path.exists(arq) and os.path.getsize(arq) > 20000:
        continue
    for k in range(3):
        time.sleep(3)
        try:
            req = urllib.request.Request(f'https://hnl.hr/povijest/rezultati-i-poretci/?sid={n}',
                                         headers={'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'})
            open(arq, 'wb').write(urllib.request.urlopen(req, timeout=60).read())
            print(n, 'ok', flush=True); break
        except Exception as e:
            print(n, 'erro', e, flush=True); time.sleep(45)
