"""Revisão GUF1 (24/12/2026): para cada edição, os rebaixados marcados no pacote e as linhas da página da RSSSF com
"relegat"/"promot"/"reprieve"/"withdr" (até a seção das copas ou da 2ª divisão), para conferir à mão. Só leitura.
Uso (raiz): python -I revisao/GUF1/rebaixados.py [slug] [prefixo_pagina]"""
import csv, re, sys, html
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1] if len(sys.argv) > 1 else 'cay-1'
P = f'data/coleta/{SLUG}/pacote/'
reb = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    if r['situacao'] in ('rebaixado', 'acesso'):
        reb[r['temporada']].append(f"{r['posicao']}.{r['clube']}({r['situacao']})")
ids = defaultdict(set)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    m = re.match(r'rsssf:([^:]+):', j['fonte_id'] or '')
    if m:
        ids[j['temporada']].add(m.group(1))
eds = [e['temporada'] for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]
for t in eds:
    print('==', t, '| pacote:', reb.get(t, []), '| páginas:', sorted(ids.get(t, [])))
