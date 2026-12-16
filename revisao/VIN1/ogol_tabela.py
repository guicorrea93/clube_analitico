"""Revisão VIN1 (16/12/2026): soma os jogos de uma edição do cache do ogol da coleta (data/cache/ogol-vin-1/<id>.json) e
imprime a tabela (3 pontos por vitória) e os jogos por rodada. Só leitura.
Uso (raiz): python -I revisao/VIN1/ogol_tabela.py <id_ogol> [jogos]"""
import json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open(f'data/cache/ogol-vin-1/{sys.argv[1]}.json', encoding='utf-8'))
t = defaultdict(lambda: [0] * 7)
for j in d:
    if j['gols_mandante'] is None:
        continue
    for c, gp, gc in ((j['mandante'], j['gols_mandante'], j['gols_visitante']), (j['visitante'], j['gols_visitante'], j['gols_mandante'])):
        r = t[c]; r[0] += 1; r[4] += gp; r[5] += gc
        if gp > gc: r[1] += 1; r[6] += 3
        elif gp == gc: r[2] += 1; r[6] += 1
        else: r[3] += 1
for i, (c, r) in enumerate(sorted(t.items(), key=lambda x: (-x[1][6], -(x[1][4] - x[1][5]), -x[1][4])), 1):
    print(f'{i:2d} {c:28s} J{r[0]:3d} V{r[1]:3d} E{r[2]:3d} D{r[3]:3d} {r[4]:3d}-{r[5]:<3d} {r[6]:3d}')
print('jogos sem placar:', sum(1 for j in d if j['gols_mandante'] is None))
if len(sys.argv) > 2:
    for j in sorted(d, key=lambda j: (j['data'] or '', j['rodada'] or 0)):
        print(j['data'], j['fase'], j['mandante'], j['resultado'], j['visitante'])
