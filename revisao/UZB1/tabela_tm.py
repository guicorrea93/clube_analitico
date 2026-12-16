"""Revisão UZB1: classificação do pacote x tabela refeita dos jogos do transfermarkt (2007 a 2026; 2018 só a primeira
fase, contra a tabela publicada da fase "Liga"). Mostra só as linhas diferentes (J, V, E, D, GP, GC; os pontos sem os
ajustes). Uso (raiz): python -I revisao/UZB1/tabela_tm.py > revisao/UZB1/tabela_tm.txt"""
import csv, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/UZB1')
import tm
from tm_nomes import TM
sys.stdout.reconfigure(encoding='utf-8')
cf = defaultdict(list)
for r in csv.DictReader(open('data/coleta/uzb-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
for r in csv.DictReader(open('data/coleta/uzb-1/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    if r['temporada'] == '2018' and r['fase'] == 'Liga':
        cf['2018L'].append(r)
T = Counter()
for a in range(2007, 2027):
    tp = str(a)
    t = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
    for j in tm.ler(f'data/cache/revisao/UZB1/tm_{a - 1}.html'):
        if j['gm'] is None:
            continue
        for c, x, y in ((TM[j['m']], j['gm'], j['gv']), (TM[j['v']], j['gv'], j['gm'])):
            t[c][0] += 1; t[c][1] += x > y; t[c][2] += x == y; t[c][3] += x < y; t[c][4] += x; t[c][5] += y
    for r in cf['2018L' if a == 2018 else tp]:
        p = tuple(int(r[k] or 0) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra'))
        q = tuple(t[r['clube']])
        T['linhas'] += 1
        if p == q:
            T['iguais'] += 1
        else:
            print(tp, r['clube'], 'pacote', p, 'tm', q)
print(dict(T))
