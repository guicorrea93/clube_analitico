"""RC6/AS3: rodada do pacote (base de 16/12 e atual) x transfermarkt (cache da 1ª revisão, data/cache/revisao/THA1).
Os nomes do transfermarkt vão para a identidade do pacote de cada versão. Só leitura.
Uso (raiz): python -I revisao/RC6/AS3/rodadas_tm_rc6.py <partidas_base.csv> <partidas_atual.csv>"""
import csv, glob, sys
from collections import Counter
sys.path.insert(0, 'revisao/THA1')
import tm
from nomes import TM, pacote_nome
from comparar_jogos import tp_tm
sys.stdout.reconfigure(encoding='utf-8')
def novo(n, tp):
    if n == 'Uthai Thani' and int(tp[:4]) < 2019:
        return 'Air Force United'
    return n
def carregar(f):
    return {(j['temporada'], j['data'], j['mandante'], j['visitante']): j for j in csv.DictReader(open(f, encoding='utf-8'))}
pb, pa = carregar(sys.argv[1]), carregar(sys.argv[2])
c = Counter()
for f in sorted(glob.glob('data/cache/revisao/THA1/tm_20*.html')):
    s = f.split('tm_')[1][:-5]
    if s == '2010':
        continue
    tp = tp_tm(s)
    for x in tm.ler(f):
        mb, vb = pacote_nome(TM[x['m']], tp), pacote_nome(TM[x['v']], tp)
        ma, va = novo(TM[x['m']], tp), novo(TM[x['v']], tp)
        jb = pb.get((tp, x['data'], mb, vb)); ja = pa.get((tp, x['data'], ma, va))
        if jb:
            c[(tp, 'base casado')] += 1
            if jb['rodada'] != str(x['rodada']):
                c[(tp, 'base diferente')] += 1
        if ja:
            c[(tp, 'atual casado')] += 1
            if ja['rodada'] != str(x['rodada']):
                c[(tp, 'atual diferente')] += 1
                print('ATUAL', tp, x['data'], ma, va, 'pacote', ja['rodada'], 'tm', x['rodada'], '| base', jb['rodada'] if jb else '?')
for k in sorted(c):
    print(k, c[k])
