"""Revisão do grupo de 24/12/2026: pista de rebaixados que faltam ou sobram. Para cada par de edições seguidas com
classificação completa (3 linhas ou mais), lista (a) quem sai da liga sem a marca "rebaixado" e (b) quem tem a marca e joga
a edição seguinte. É só pista: desistências, fusões e liga que aumenta ou encolhe explicam muitos casos. Só leitura.
Uso (raiz): python -I revisao/ARU1/ausentes.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
cf = defaultdict(dict)
for r in csv.DictReader(open(f'data/coleta/{S}/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = r['situacao']
eds = [e['temporada'] for e in csv.DictReader(open(f'data/coleta/{S}/pacote/edicoes.csv', encoding='utf-8'))]
for a, b in zip(eds, eds[1:]):
    if len(cf[a]) < 3 or len(cf[b]) < 3:
        continue
    sai = [c for c, s in cf[a].items() if c not in cf[b] and 'rebaix' not in s]
    fica = [c for c, s in cf[a].items() if c in cf[b] and 'rebaix' in s]
    if sai or fica:
        print(f'{S} {a} -> {b}: saem sem a marca: {sai or "-"} | marcados e jogam {b}: {fica or "-"}')
