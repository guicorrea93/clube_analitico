"""Revisão NZLC (23/12/2026): baixa as páginas de conferência da nzl-copa para data/cache/revisao/NZLC/ (1 pedido a cada 2 s,
nunca baixa de novo, trata 429). Uso (raiz): python -I revisao/NZLC/baixar.py <nome_arquivo> <url> [<nome> <url> ...]"""
import sys, time, urllib.request, urllib.error
from pathlib import Path

CACHE = Path('data/cache/revisao/NZLC')
UA = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}
args = sys.argv[1:]
for nome, url in zip(args[::2], args[1::2]):
    f = CACHE / nome
    if f.exists() and f.stat().st_size > 0:
        print('cache', f); continue
    for tent in range(3):
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
            f.write_bytes(b); print('ok', f, len(b)); break
        except urllib.error.HTTPError as e:
            print('HTTP', e.code, url)
            if e.code == 429:
                time.sleep(45); continue
            break
        except Exception as e:
            print('erro', e, url); break
    time.sleep(2)
