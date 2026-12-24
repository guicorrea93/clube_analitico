"""Revisão NCA1 (24/12/2026): para cada edição com classificação completa, os clubes que não jogam a edição seguinte
(candidatos a rebaixado) x os marcados como rebaixados no pacote; e a linha "Relegated"/"relegation" das páginas da RSSSF.
Só leitura. Uso (raiz): python -I revisao/NCA1/rebaixados.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'
eds = list(csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')))
cl = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cl[r['temporada']].append(r)
for a, b in zip(eds, eds[1:]):
    ta, tb = a['temporada'], b['temporada']
    ca = {r['clube'] for r in cl[ta]}
    cb = {r['clube'] for r in cl[tb]}
    if len(ca) < 4 or len(cb) < 4:
        continue
    # da Apertura para o Clausura da mesma temporada não há rebaixamento
    if 'Apertura' in ta and 'Clausura' in tb:
        if ca - cb:
            print(f'{ta} -> {tb}: saíram no meio da temporada:', sorted(ca - cb))
        continue
    saiu = ca - cb
    marc = {r['clube'] for r in cl[ta] if r['situacao'] == 'rebaixado'}
    if saiu != marc:
        print(f'{ta} -> {tb}: saíram {sorted(saiu)} | marcados {sorted(marc)} | entraram {sorted(cb - ca)}')
