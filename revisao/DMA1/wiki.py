"""Revisão DMA1 (cópia de revisao/GRN1/wiki.py) (24/12/2026): mostra o wikitext de uma página da Wikipédia guardada no cache (JSON da API parse).
Uso (raiz): python -I revisao/GRN1/wiki.py <PREFIXO> <arquivo.json> [...]"""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
for f in sys.argv[2:]:
    d = json.load(open(f'data/cache/revisao/{sys.argv[1]}/{f}', encoding='utf-8'))
    print('=====', f)
    print(d['parse']['wikitext']['*'] if 'parse' in d else d)
