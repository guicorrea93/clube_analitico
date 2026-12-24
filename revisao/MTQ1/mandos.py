"""Revisão MTQ1/GLP1 (24/12/2026): nas fases de liga, os pares com o mesmo mando repetido (m x v 2 vezes): diz se o jogo de
volta (v x m) existe, e lista as duas linhas (data, rodada, placar, fonte_id, observação). Só leitura.
Uso (raiz): python -I revisao/MTQ1/mandos.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
js = list(csv.DictReader(open(f'data/coleta/{S}/pacote/partidas.csv', encoding='utf-8')))
g = defaultdict(list)
for j in js:
    g[(j['temporada'], j['fase'], j['grupo'])].append(j)
for (t, f, gr), L in sorted(g.items()):
    par = defaultdict(list)
    for j in L:
        par[(j['mandante'], j['visitante'])].append(j)
    for (m, v), x in par.items():
        if len(x) > 1 and 'Final' not in f:
            volta = par.get((v, m), [])
            print(f"{t} | {f} | {m} x {v}: {len(x)}x; volta {v} x {m}: {len(volta)}x")
            for j in x + volta:
                print('    ', j['data'] or 's/d', 'r' + j['rodada'], j['mandante'], f"{j['gols_mandante']}-{j['gols_visitante']}", j['visitante'], j['resultado_especial'], j['fonte_id'], (j['observacao'] or '')[:110])
