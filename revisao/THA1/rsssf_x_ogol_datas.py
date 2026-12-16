"""Revisão THA1: nas temporadas com jogos do ogol, as datas do pacote que diferem MAIS de 1 dia da RSSSF (mesmo jogo:
par e mando), e o que dizem o transfermarkt e o Soccerway. Lê a RSSSF pelo leitor da própria coleta (só leitura).
Uso (raiz): python -I revisao/THA1/rsssf_x_ogol_datas.py > revisao/THA1/rsssf_x_ogol_datas.txt"""
import csv, datetime, sys
from collections import defaultdict
sys.path.insert(0, 'coleta/tha-1')
sys.path.insert(0, 'revisao/THA1')
import fontes  # coleta/tha-1/fontes.py (RSSSF com os nomes de exibição)
from par import jogos_par
sys.stdout.reconfigure(encoding='utf-8')
D = datetime.date.fromisoformat
pac = defaultdict(list)
for j in csv.DictReader(open('data/coleta/tha-1/pacote/partidas.csv', encoding='utf-8')):
    if j['fonte'] == 'ogol':
        pac[j['temporada']].append(j)
n = 0
for tp, js in pac.items():
    try:
        rs = fontes.rsssf_jogos(tp)
    except Exception as e:  # noqa
        print(tp, 'sem RSSSF', e); continue
    por = defaultdict(list)
    for x in rs:
        por[(x['mandante'], x['visitante'])].append(x)
    for j in js:
        c = por.get((j['mandante'], j['visitante']))
        if not c:
            continue
        x = min(c, key=lambda x: abs((D(x['data']) - D(j['data'])).days) if x.get('data') else 999)
        if not x.get('data'):
            continue
        dd = (D(j['data']) - D(x['data'])).days
        if abs(dd) > 1:
            n += 1
            outros = [(r[0], r[1], r[3]) for r in jogos_par(tp, j['mandante'], j['visitante']) if r[0] != 'pacote' and r[2] == j['mandante']]
            print(tp, j['data'], j['mandante'], f"{j['gols_mandante']}-{j['gols_visitante']}", j['visitante'], '| RSSSF', x['data'],
                  f"{x['gm']}-{x['gv']}", '|', outros)
print('total', n)
