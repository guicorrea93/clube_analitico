"""Revisão LBY1: tabela da fase final (ou da fase única) calculada só com os jogos do Soccerway x campeão e vice do pacote
lby-1, nas temporadas em que a fase decisiva cai inteira na amostra do Soccerway (o fim de cada temporada).
Pênaltis: o Soccerway soma 1 ao vencedor da disputa (2021 e 2025/26); aqui as finais em jogo único não entram.
Só leitura. Uso (raiz): python -I revisao/LBY1/sw_fase_final.py > revisao/LBY1/sw_fase_final.txt"""
import csv, sys, glob, os
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/LBY1')
from sw_ler import jogos
from sw_x_pacote import NOME, TEMP
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/lby-1/pacote/'
ed = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
fase = defaultdict(list)
for r in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    fase[(r['temporada'], r['fase'], r['grupo'])].append(r)
ALVO = {'2013/14': ('Fase final', ''), '2016': ('Fase final', ''), '2017/18': ('Fase final', ''),
        '2021/22': ('Fase final', ''), '2022/23': ('Fase final', ''), '2023/24': ('Fase final', ''),
        '2024/25': ('Hexagonal final', ''), '2025/26-1': ('Fase final', '1'), '2025/26-2': ('Fase final', '2'),
        '2005/06': ('Fase final', ''), '2009/10': ('Primeira fase', ''), '2008/09': ('Fase única', ''),
        '2007/08': ('Fase única', ''), '2006/07': ('Fase única', ''), '2004/05': ('Fase única', '')}
sw = defaultdict(list)
for f in glob.glob('data/cache/revisao/LBY1/sw_*.html'):
    t = TEMP[os.path.basename(f)[3:-5]]
    for j in jogos(f):
        sw[t].append((j['data'], NOME.get(j['m']), NOME.get(j['v']), j['g'], j['rodada']))
for alvo, (fs, gr) in ALVO.items():
    t = alvo.split('-')[0] if alvo.startswith('2025/26') else alvo
    js = fase[(t, fs, gr)]
    clubes = {r['mandante'] for r in js} | {r['visitante'] for r in js}
    ini = min(r['data'] for r in js if r['data'])
    fim = max(r['data'] for r in js if r['data'])
    tab = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
    n = 0
    for (d, m, v, g, rod) in sw[t]:
        if g is None or m not in clubes or v not in clubes or d < ini or d > fim or rod == 'Final':
            continue
        n += 1
        for a, b, ga, gb in ((m, v, g[0], g[1]), (v, m, g[1], g[0])):
            x = tab[a]
            x[0] += 1; x[4] += ga; x[5] += gb
            x[1 if ga > gb else 2 if ga == gb else 3] += 1
    ordem = sorted(tab.items(), key=lambda kv: (-(3 * kv[1][1] + kv[1][2]), -(kv[1][4] - kv[1][5]), -kv[1][4]))
    print(f'== {alvo} ({fs} {gr}): {len(js)} jogos no pacote, {n} do Soccerway no período {ini}..{fim}; '
          f'pacote: campeão {ed[t]["campeao"]}, vice {ed[t]["vice"]}')
    for c, x in ordem:
        print(f'   {c:28} {x[0]:2} {x[1]:2} {x[2]:2} {x[3]:2} {x[4]:3}-{x[5]:<3} {3 * x[1] + x[2]:3}')
