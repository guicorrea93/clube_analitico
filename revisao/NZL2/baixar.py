"""Revisão NZL2 (23/12/2026): baixa páginas para a conferência (cache em data/cache/revisao/NZL2/, nunca baixa de novo).
1 pedido a cada 2 s, User-Agent identificável, trata 429. Uso (raiz): python -I revisao/NZL2/baixar.py <nome> <url> [...]
(pares nome url; o nome vira o arquivo do cache)."""
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

C = Path('data/cache/revisao/NZL2')
C.mkdir(parents=True, exist_ok=True)
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
args = sys.argv[1:]
for nome, url in zip(args[::2], args[1::2]):
    f = C / nome
    if f.exists() and f.stat().st_size > 0:
        print('cache', nome)
        continue
    for tent in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            dados = urllib.request.urlopen(req, timeout=60).read()
            f.write_bytes(dados)
            print('ok', nome, len(dados))
            break
        except urllib.error.HTTPError as e:
            print('erro', e.code, nome)
            if e.code == 429:
                time.sleep(45)
                continue
            break
        except Exception as e:  # noqa: BLE001
            print('erro', e, nome)
            break
    time.sleep(2)
