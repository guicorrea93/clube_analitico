"""Revisão FIJ2/NCL2/TAH2 (23/12/2026): baixa páginas para data/cache/revisao/<PREFIXO>/ (educado: 2 s, cache, 429).
Uso (raiz): python -I revisao/FIJ2/baixar.py <PREFIXO> <nome_arquivo> <url> [<nome> <url> ...]"""
import sys, time, os, urllib.request, urllib.error
PRE = sys.argv[1]
D = f'data/cache/revisao/{PRE}/'
os.makedirs(D, exist_ok=True)
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
args = sys.argv[2:]
for nome, url in zip(args[::2], args[1::2]):
    if os.path.exists(D + nome):
        print('cache', nome); continue
    for tent in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60)
            open(D + nome, 'wb').write(r.read()); print('ok', nome); break
        except urllib.error.HTTPError as e:
            print('HTTP', e.code, nome)
            if e.code == 429: time.sleep(45); continue
            break
        except Exception as e:
            print('erro', nome, e); break
    time.sleep(2)
