"""Revisão GRN1 (24/12/2026): rebaixados do pacote da grn-1 x quem some (ou fica) na edição seguinte com classificação.
Só leitura. Uso (raiz): python -I revisao/GRN1/rebaixados.py"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/grn-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
eds = [e['temporada'] for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')) if len(cf[e['temporada']]) >= 8]
for a, b in zip(eds, eds[1:]):
    ca = {r['clube']: r for r in cf[a]}; cb = {r['clube'] for r in cf[b]}
    reb = {c for c, r in ca.items() if r['situacao'] == 'rebaixado'}
    saem = set(ca) - cb
    print(f'{a} -> {b}: rebaixados {sorted(reb)} | saem sem marca: {sorted(saem - reb)} | marcados e ficam: {sorted(reb & cb)} | entram: {sorted(cb - set(ca))}')
