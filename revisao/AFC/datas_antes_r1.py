"""Jogos com data anterior em mais de 30 dias à 1ª rodada da mesma fase (sinal de ano errado). python -I revisao/AFC/datas_antes_r1.py"""
import csv, sys, datetime, statistics
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
D = datetime.date.fromisoformat
tot = 0
for slug in ['tan-1', 'ang-1', 'cod-1', 'sdn-1', 'mli-1']:
    pa = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
    fase = defaultdict(list)
    for p in pa:
        if p['data']: fase[(p['temporada'], p['fase'])].append(p)
    for k, js in fase.items():
        r1 = [D(p['data']) for p in js if p['rodada'] == '1']
        if not r1: continue
        ini = min(r1)
        ruins = [p for p in js if D(p['data']) < ini - datetime.timedelta(days=30)]
        if ruins:
            tot += len(ruins)
            print(slug, k, 'r1', ini, len(ruins), [(p['data'], 'r' + p['rodada'], p['mandante'], p['gols_mandante'] + '-' + p['gols_visitante'], p['visitante']) for p in ruins[:4]])
print('total', tot)
