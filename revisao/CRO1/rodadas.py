"""Revisão CRO1: rodada do pacote x rodada ("N. kolo") da hnl.hr e do transfermarkt, jogo a jogo (mesma data e clubes).
Uso (raiz): python -I revisao/CRO1/rodadas.py > revisao/CRO1/rodadas.txt"""
import csv, re, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/CRO1'); sys.stdout.reconfigure(encoding='utf-8')
import hnl, tm
from comparar_hnl import nome
from comparar_tm import nome as nome_tm
pj = defaultdict(list)
for j in csv.DictReader(open('data/coleta/cro-1/pacote/partidas.csv', encoding='utf-8')):
    pj[j['temporada']].append(j)
tot = Counter(); por_t = defaultdict(Counter)
for t in hnl.TEMPS:
    idx = {}
    for h in hnl.ler(t)['jogos']:
        if h['rodada'] and '"B"' not in h['fase']:
            idx[(nome(t, h['m']), nome(t, h['v']), h['data'])] = int(re.match(r'(\d+)', h['rodada']).group(1))
    tmi = {}
    if t >= '2004':
        for x in tm.ler(f"data/cache/revisao/CRO1/tm_KR1_{t[:4]}.html"):
            if isinstance(x['rodada'], int):
                tmi[(nome_tm(t, x['m']), nome_tm(t, x['v']), x['data'])] = x['rodada']
    for p in pj[t]:
        k = (p['mandante'], p['visitante'], p['data'])
        r = int(p['rodada']) if p['rodada'] else None
        o = tmi.get(k) or idx.get(k)
        if o is None:
            tot['sem_ref'] += 1; continue
        # nas fases finais a hnl recomeça a contagem: só compara a fase regular / liga
        if p['fase'] not in ('Liga', 'Fase regular'):
            continue
        if r == o:
            tot['igual'] += 1
        else:
            tot['diferente'] += 1; por_t[t]['dif'] += 1
            print(f"{t} {p['data']} {p['mandante']} x {p['visitante']}: pacote rodada {r} | {'tm' if k in tmi else 'hnl'} {o}")
print(tot); print({t: dict(c) for t, c in por_t.items()})
