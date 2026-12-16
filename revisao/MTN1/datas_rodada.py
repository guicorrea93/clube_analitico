"""Revisão MTN1: jogos com data longe (mais de 60 dias) da mediana da rodada, por edição (pista de ano errado ou de data
herdada). Só leitura. Uso (raiz): python -I revisao/MTN1/datas_rodada.py > revisao/MTN1/datas_rodada.txt"""
import csv, sys, statistics, datetime as dt
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/mtn-1/pacote/partidas.csv'
g = defaultdict(list)
for j in csv.DictReader(open(P, encoding='utf-8')):
    if j['data'] and j['rodada']:
        g[(j['temporada'], j['fase'], j['grupo'], j['rodada'])].append(j)
for k, js in sorted(g.items()):
    ords = [dt.date.fromisoformat(j['data']).toordinal() for j in js]
    med = statistics.median(ords)
    for j, o in zip(js, ords):
        if abs(o - med) > 60:
            print(f"{k[0]}\trodada {k[3]}\t{j['data']}\t(mediana {dt.date.fromordinal(int(med))})\t{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}\t{j['fonte_id']}")
