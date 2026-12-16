"""Revisão GUY1 (16/12/2026): compara os jogos do ogol (cache que a coleta baixou e só usou para os escudos,
data/cache/ogol-guy-1/*.json) com os jogos do pacote da guy-1. Casa por data (±1 dia; ou ±N dias: comparar_ogol.py N) + par de clubes; diz placar e mando
diferentes. Nomes do ogol -> pacote pela coluna nomes_fonte do clubes.csv (prefixo "ogol:"). Só leitura.
Uso (raiz): python -I revisao/GUY1/comparar_ogol.py"""
import csv, glob, json, re, sys
from collections import Counter, defaultdict
from datetime import date, timedelta

sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/guy-1/pacote/'
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
EXTRA = {'Bakewell Topp XX FC': 'Topp XX', 'Victoria Kings FC': 'Victoria Kings', 'Milerock Fc': 'Milerock', 'Police': 'Guyana Police Force',
         'Anns Grove United': "Ann's Grove United", "Ann's Grove United": "Ann's Grove United", 'Santos FC': 'Santos (Guiana)',
         'Western Tigers': 'Western Tigers (Guiana)', 'Real Victoria Kings': 'Victoria Kings', 'Monedderlust FC': 'Monedderlust'}
mapa.update(EXTRA)
og = []
for f in glob.glob('data/cache/ogol-guy-1/*.json'):
    for j in json.load(open(f, encoding='utf-8')):
        og.append(j)
pj = [j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')) if j['data']]
idx = defaultdict(list)
for j in pj:
    idx[frozenset((j['mandante'], j['visitante']))].append(j)
d = lambda s: date.fromisoformat(s)
TOL = int(sys.argv[1]) if len(sys.argv) > 1 else 1
res = Counter()
dif = []
semnome = Counter()
vistos = set()
for o in og:
    if not o.get('data'):
        continue
    m, v = mapa.get(o['mandante']), mapa.get(o['visitante'])
    if not m or not v:
        semnome[(o['mandante'], o['visitante'])] += 1
        continue
    if o['id'] in vistos:
        continue
    vistos.add(o['id'])
    cands = [j for j in idx[frozenset((m, v))] if abs((d(j['data']) - d(o['data'])).days) <= TOL]
    if not cands:
        res['sem par no pacote'] += 1
        dif.append(('sem par', o['data'], m, v, o.get('resultado'), o['url']))
        continue
    j = min(cands, key=lambda j: abs((d(j['data']) - d(o['data'])).days))
    res['casados'] += 1
    if j['data'] != o['data']:
        res['data ±1'] += 1
    gm, gv = o.get('gols_mandante'), o.get('gols_visitante')
    if j['mandante'] != m:
        res['mando trocado'] += 1
        gm, gv = gv, gm
        dif.append(('mando', j['temporada'], j['data'], j['mandante'], j['visitante'], f"{j['gols_mandante']}-{j['gols_visitante']}", o['url']))
    if gm is None:
        res['ogol sem placar'] += 1
        continue
    pp = (j['gols_mandante'], j['gols_visitante'])
    if pp == ('', ''):
        res['pacote sem placar (' + j['resultado_especial'] + ')'] += 1
        dif.append(('pacote sem placar', j['temporada'], j['data'], j['mandante'], j['visitante'], j['resultado_especial'], f'ogol {gm}-{gv}', o['url']))
        continue
    if (int(pp[0]), int(pp[1])) != (gm, gv):
        res['placar diferente'] += 1
        dif.append(('placar', j['temporada'], j['data'], j['mandante'], j['visitante'], f"pacote {pp[0]}-{pp[1]}", f'ogol {gm}-{gv}', j['resultado_especial'], o['url']))
    else:
        res['placar igual'] += 1
print(dict(res))
print('nomes do ogol sem mapa:', semnome.most_common(10))
por = Counter(j['temporada'] for j in pj)
cas = Counter()
for x in dif:
    print(*x, sep=' | ')

# resumo das datas por edição (só os casados): dias de diferença ogol - pacote
dd = defaultdict(Counter)
for o in og:
    if not o.get('data'):
        continue
    m, v = mapa.get(o.get('mandante')), mapa.get(o.get('visitante'))
    if not m or not v:
        continue
    cands = [j for j in idx[frozenset((m, v))] if abs((d(j['data']) - d(o['data'])).days) <= TOL]
    if cands:
        j = min(cands, key=lambda j: abs((d(j['data']) - d(o['data'])).days))
        dd[j['temporada']][(d(o['data']) - d(j['data'])).days] += 1
for t in sorted(dd):
    print('datas', t, dict(sorted(dd[t].items())))
