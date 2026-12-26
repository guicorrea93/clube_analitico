"""Revisão GEO1 (cópia de revisao/KAZ1): posição da classificação final do pacote x posição nas tabelas publicadas guardadas (Wikipédia en e
RSSSF), nas temporadas de fase única. Uso (raiz): python -I revisao/KAZ1/ordem_fontes.py kaz-1"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
cf = defaultdict(dict)
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = int(r['posicao'])
pub = defaultdict(lambda: defaultdict(dict))
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    if r['fase'] in ('Liga',) and r['posicao']:
        pub[r['temporada']][r['fonte'].split('/')[2]][r['clube']] = int(r['posicao'])
for t in cf:
    for fonte, tab in pub[t].items():
        d = [(c, cf[t].get(c), p) for c, p in tab.items() if cf[t].get(c) != p]
        if d:
            print(t, fonte, sorted(d, key=lambda x: x[2]))
