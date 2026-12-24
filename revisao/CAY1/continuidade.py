"""Revisão CAY1 (24/12/2026): entre duas edições seguidas com a classificação completa, quem sumiu sem a marca de rebaixado e quem
tem a marca mas joga a edição seguinte. Só leitura. Uso (raiz): python -I revisao/GUF1/continuidade.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = f'data/coleta/{sys.argv[1]}/pacote/'
cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = r['situacao']
eds = [e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]
for a, b in zip(eds, eds[1:]):
    A, B = cf[a['temporada']], cf[b['temporada']]
    if len(A) < 6 or len(B) < 6:
        continue
    sumiu = [c for c in A if c not in B and A[c] != 'rebaixado']
    volta = [c for c in A if c in B and A[c] == 'rebaixado']
    novos = [c for c in B if c not in A]
    if sumiu or volta:
        print(a['temporada'], '->', b['temporada'], '| sumiu sem marca:', sumiu, '| marcado e joga a seguinte:', volta, '| novos:', novos)
