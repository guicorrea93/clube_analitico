"""Revisão HUN1: baixa o calendário (gesamtspielplan) da NB I no transfermarkt, saison_id 1976 a 2025.
Uso (raiz): python -I revisao/HUN1/baixar_tm.py   Cache: data/cache/revisao/HUN1/tm_UNG1_<ano>.html (1 pedido a cada 3 s)."""
import os, sys, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/HUN1'
for ano in range(1976, 2001):
    arq = f'{C}/tm_UNG1_{ano}.html'
    if os.path.exists(arq) and os.path.getsize(arq) > 5000:
        continue
    for t in range(3):
        time.sleep(3)
        try:
            req = urllib.request.Request(f'https://www.transfermarkt.com/nemzeti-bajnoksag/gesamtspielplan/wettbewerb/UNG1/saison_id/{ano}',
                                         headers={'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'})
            open(arq, 'w', encoding='utf-8').write(urllib.request.urlopen(req, timeout=60).read().decode('utf-8'))
            print(ano, 'ok', flush=True)
            break
        except Exception as e:
            print(ano, 'erro', e, flush=True); time.sleep(45)
