"""Revisão ATG1 (16/12/2026; copiado de revisao/CUB1/comparar_ogol.py): compara os jogos do ogol (cache que a coleta baixou e só usou para os escudos,
data/cache/ogol-atg-1/*.json) com os jogos do pacote da atg-1. Casa por data (±1 dia; ou ±N dias: comparar_ogol.py N) + par de clubes; diz placar e mando
diferentes. Nomes do ogol -> pacote pela coluna nomes_fonte do clubes.csv (prefixo "ogol:"). Só leitura.
Uso (raiz): python -I revisao/ATG1/comparar_ogol.py [tolerância em dias]. Com ajusta(): Celtics 2012/13 e Jennings United 2008/09."""
import csv, glob, json, re, sys
from collections import Counter, defaultdict
from datetime import date, timedelta

sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/atg-1/pacote/'
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
EXTRA = {}


def ajusta(o, m, v):
    """ATG1: o ogol chama de "Goldsmitty Celtic" o Celtics de 2012/13 e de "Grenades FC" o Jennings United de 2008/09."""
    d0 = o.get('data') or ''
    def f(nome, atual):
        if nome == 'Goldsmitty Celtic' and '2012-07' <= d0 <= '2013-06':
            return 'Celtics'
        if nome == 'Grenades FC' and '2008-07' <= d0 <= '2009-06':
            return 'Jennings United'
        return atual
    return f(o['mandante'], m), f(o['visitante'], v)
mapa.update(EXTRA)
og = []
for f in glob.glob('data/cache/ogol-atg-1/*.json'):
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
    m, v = ajusta(o, m, v)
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
    m, v = ajusta(o, mapa.get(o.get('mandante')), mapa.get(o.get('visitante')))
    if not m or not v:
        continue
    cands = [j for j in idx[frozenset((m, v))] if abs((d(j['data']) - d(o['data'])).days) <= TOL]
    if cands:
        j = min(cands, key=lambda j: abs((d(j['data']) - d(o['data'])).days))
        dd[j['temporada']][(d(o['data']) - d(j['data'])).days] += 1
for t in sorted(dd):
    print('datas', t, dict(sorted(dd[t].items())))
