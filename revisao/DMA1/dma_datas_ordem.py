"""Revisão DMA1 (24/12/2026): em cada edição do pacote da dma-1, as datas na ordem da linha da página (fonte_id rsssf:<pág>:<linha>)
que voltam mais de 45 dias em relação à anterior (sinal de ano errado numa temporada que cruza o ano) e a faixa de meses.
Só leitura. Uso (raiz): python -I revisao/DMA1/dma_datas_ordem.py"""
import csv, sys
from collections import defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
por = defaultdict(list)
for j in csv.DictReader(open('data/coleta/dma-1/pacote/partidas.csv', encoding='utf-8')):
    if j['data'] and j['fonte_id'].startswith('rsssf:'):
        _, pag, lin = j['fonte_id'].split()[0].split(':')
        por[j['temporada']].append((pag, int(lin), date.fromisoformat(j['data']), j['mandante'], j['visitante']))
for t, js in por.items():
    js.sort()
    for a, b in zip(js, js[1:]):
        if a[0] == b[0] and (a[2] - b[2]).days > 45:
            print(t, 'VOLTA', a[2], '->', b[2], b[3], 'x', b[4], f'(linha {b[1]})')
    print(t, 'de', min(x[2] for x in js), 'a', max(x[2] for x in js), '|', len(js), 'jogos com data')
