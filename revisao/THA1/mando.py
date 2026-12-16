"""Revisão THA1: jogos do pacote com o mando invertido. Para cada par com o mesmo mandante nos dois jogos (varredura) e
para cada jogo que o Soccerway/transfermarkt dão na MESMA data com o mando trocado, diz qual jogo e o que as fontes dão.
Só leitura. Uso (raiz): python -I revisao/THA1/mando.py > revisao/THA1/mando.txt"""
import csv, sys
from collections import Counter, defaultdict
sys.path.insert(0, 'revisao/THA1')
from par import jogos_par
sys.stdout.reconfigure(encoding='utf-8')
js = list(csv.DictReader(open('data/coleta/tha-1/pacote/partidas.csv', encoding='utf-8')))
rep = Counter((j['temporada'], j['mandante'], j['visitante']) for j in js)
pares = {(tp, frozenset((m, v))) for (tp, m, v), n in rep.items() if n > 1}
achou = []
vistos = set()
for j in js:
    tp = j['temporada']
    fontes = [r for r in jogos_par(tp, j['mandante'], j['visitante']) if r[0] != 'pacote' and r[1] == j['data']]
    inv = [r for r in fontes if r[2] != j['mandante']]
    igual = [r for r in fontes if r[2] == j['mandante']]
    repetido = (tp, frozenset((j['mandante'], j['visitante']))) in pares
    if inv and not igual:
        achou.append((tp, j['data'], j['mandante'], j['gols_mandante'] + '-' + j['gols_visitante'], j['visitante'], j['fonte'],
                       'par repetido' if repetido else 'par NÃO repetido', '; '.join(f'{r[0]} {r[2]} {r[3]} {r[4]}' for r in inv)))
        vistos.add((tp, frozenset((j['mandante'], j['visitante']))))
for a in achou:
    print(*a, sep=' | ')
print('total com 2ª fonte:', len(achou))
print('pares repetidos sem 2ª fonte na data:')
for p in sorted(pares - vistos, key=lambda x: x[0]):
    print('  ', p[0], ' x '.join(sorted(p[1])), [(r[0], r[1], r[2], r[3], r[4]) for r in jogos_par(p[0], *sorted(p[1]))])
