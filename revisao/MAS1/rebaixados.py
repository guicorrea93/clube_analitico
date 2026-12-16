"""Revisão MAS1: rebaixados do pacote mas-1 contra a temporada seguinte (quem saiu sem marca, quem tem marca e voltou).
Só leitura. Uso (raiz): python -I revisao/MAS1/rebaixados.py"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/mas-1/pacote/'
eds = [e['temporada'] for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]
cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = r
for a, b in zip(eds, eds[1:]):
    sai = [c for c in cf[a] if c not in cf[b]]
    entra = [c for c in cf[b] if c not in cf[a]]
    reb = [c for c, r in cf[a].items() if 'rebaix' in r['situacao']]
    print(f'{a} -> {b}: {len(cf[a])} -> {len(cf[b])} clubes')
    print('   rebaixados marcados:', ', '.join(f"{c} ({cf[a][c]['posicao']}º)" for c in reb) or '-')
    sm = [c for c in sai if c not in reb]
    if sm:
        print('   SAIU SEM MARCA:', ', '.join(f"{c} ({cf[a][c]['posicao']}º)" for c in sm))
    vm = [c for c in reb if c in cf[b]]
    if vm:
        print('   MARCADO E FICOU:', ', '.join(vm))
    print('   entraram:', ', '.join(entra) or '-')
last = eds[-1]
print(last, 'rebaixados marcados:', [(c, r['posicao']) for c, r in cf[last].items() if 'rebaix' in r['situacao']])
