"""Revisão DMA1 (24/12/2026): tabela de uma edição do pacote da dma-1 até uma data (3 pontos por vitória), com a opção de
trocar o placar de um jogo (para testar o placar do ogol). Só leitura.
Uso (raiz): python -I revisao/DMA1/dma_tabela_data.py <temporada> <data_limite AAAA-MM-DD> [AAAA-MM-DD,mandante,gm,gv]"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
t, lim = sys.argv[1], sys.argv[2]
troca = sys.argv[3].split(',') if len(sys.argv) > 3 else None
tab = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
for j in csv.DictReader(open('data/coleta/dma-1/pacote/partidas.csv', encoding='utf-8')):
    if j['temporada'] != t or not j['data'] or j['data'] > lim or j['gols_mandante'] == '' or j['resultado_especial'] in ('abd',):
        continue
    gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
    if troca and j['data'] == troca[0] and j['mandante'] == troca[1]:
        gm, gv = int(troca[2]), int(troca[3])
    for c, a, b in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
        r = tab[c]; r[0] += 1; r[4] += a; r[5] += b
        r[1 if a > b else 2 if a == b else 3] += 1
for c, r in sorted(tab.items(), key=lambda x: (-(3 * x[1][1] + x[1][2]), -(x[1][4] - x[1][5]), -x[1][4])):
    print(f'{c:22s} {r[0]:2d} {r[1]:2d} {r[2]:2d} {r[3]:2d} {r[4]:3d}-{r[5]:<3d} {3 * r[1] + r[2]:3d}')
