"""Revisão THA1: rodada do pacote x rodada do transfermarkt (mesmo jogo: temporada, data, mandante, visitante).
Só leitura. Uso (raiz): python -I revisao/THA1/rodadas_tm.py > revisao/THA1/rodadas_tm.txt"""
import csv, glob, sys
from collections import Counter
sys.path.insert(0, 'revisao/THA1')
import tm
from nomes import TM, pacote_nome
from comparar_jogos import tp_tm
sys.stdout.reconfigure(encoding='utf-8')
pj = {(j['temporada'], j['data'], j['mandante'], j['visitante']): j for j in
      csv.DictReader(open('data/coleta/tha-1/pacote/partidas.csv', encoding='utf-8'))}
c = Counter()
for f in sorted(glob.glob('data/cache/revisao/THA1/tm_20*.html')):
    s = f.split('tm_')[1][:-5]
    if s == '2010':
        continue
    tp = tp_tm(s)
    for x in tm.ler(f):
        m, v = pacote_nome(TM[x['m']], tp), pacote_nome(TM[x['v']], tp)
        j = pj.get((tp, x['data'], m, v))
        if not j:
            continue
        c[(tp, 'casado')] += 1
        if j['rodada'] != str(x['rodada']):
            c[(tp, 'rodada diferente')] += 1
            print(tp, x['data'], m, v, 'pacote', j['rodada'], 'transfermarkt', x['rodada'])
for k in sorted(c):
    print(k, c[k])
