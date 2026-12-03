"""Datas fora de ordem: em cada edição/fase, rodada maior com data muito anterior à rodada menor (sinal de ano errado).
python -I revisao/AFC/datas_ordem.py"""
import csv, sys, datetime
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
for slug in ['tan-1', 'ang-1', 'cod-1', 'sdn-1', 'mli-1']:
    pa = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')))
    ed = defaultdict(list)
    for p in pa:
        if p['data']: ed[p['temporada']].append(p)
    for t, js in ed.items():
        ds = sorted(datetime.date.fromisoformat(p['data']) for p in js)
        span = (ds[-1] - ds[0]).days
        # por fase e rodada
        rod = defaultdict(list)
        for p in js:
            if p['rodada'].isdigit(): rod[(p['fase'], p['grupo'], int(p['rodada']))].append(datetime.date.fromisoformat(p['data']))
        ruins = []
        for (f, g, r), dd in rod.items():
            ant = rod.get((f, g, r - 1))
            if ant and min(dd) < min(ant) - datetime.timedelta(days=150):
                ruins.append((f, g, r, str(min(ant)), str(min(dd))))
        anos = sorted({d.year for d in ds})
        if ruins or span > 420:
            print(slug, t, 'span', span, 'dias', ds[0], ds[-1], ruins[:4])
