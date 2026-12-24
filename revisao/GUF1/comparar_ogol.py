"""Revisão GUF1 (adaptado de revisao/LCA1/comparar_ogol.py em 24/12/2026): compara os jogos do ogol (cache que a coleta baixou e só
usou para os escudos, data/cache/ogol-<slug>/*.json) com os jogos do pacote. Casa por par de clubes + data (±TOL dias); diz placar e
mando diferentes, e conta por edição (edição do ogol pelo edicoes.json do cache). Nomes do ogol -> pacote pela coluna nomes_fonte
do clubes.csv (prefixo "ogol:"). Só leitura.
Uso (raiz): python -I revisao/GUF1/comparar_ogol.py <slug> [TOL]"""
import csv, glob, json, os, sys
from collections import Counter, defaultdict
from datetime import date

sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
TOL = int(sys.argv[2]) if len(sys.argv) > 2 else 1
P = f'data/coleta/{SLUG}/pacote/'
C = f'data/cache/ogol-{SLUG}/'
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
ed = {str(e['id']): e['nome'] for e in json.load(open(C + 'edicoes.json', encoding='utf-8'))}
og = []
for f in glob.glob(C + '*.json'):
    b = os.path.basename(f)[:-5]
    if b == 'edicoes':
        continue
    for j in json.load(open(f, encoding='utf-8')):
        if 'data' in j:
            j['ed'] = ed.get(b, '?')
            og.append(j)
pj = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
idx = defaultdict(list)
for j in pj:
    idx[frozenset((j['mandante'], j['visitante']))].append(j)
d = lambda s: date.fromisoformat(s)
res = defaultdict(Counter)
dif = []
semnome = Counter()
vistos = set()
usados = set()
for o in sorted(og, key=lambda o: (o['ed'], o.get('data') or '')):
    t = o['ed']
    if o['id'] in vistos:
        res[t]['repetido no ogol'] += 1
        continue
    vistos.add(o['id'])
    res[t]['ogol'] += 1
    m, v = mapa.get(o['mandante']), mapa.get(o['visitante'])
    if not m or not v:
        semnome[(o['mandante'], o['visitante'])] += 1
        res[t]['nome sem mapa'] += 1
        continue
    if not o.get('data'):
        res[t]['ogol sem data'] += 1
        continue
    cands = [j for j in idx[frozenset((m, v))] if j['data'] and abs((d(j['data']) - d(o['data'])).days) <= TOL and j['id'] not in usados]
    if not cands:
        # par sem data no pacote, na mesma edição?
        sd = [j for j in idx[frozenset((m, v))] if not j['data'] and j['temporada'] == t and j['id'] not in usados]
        if sd:
            res[t]['casado com jogo SEM data no pacote'] += 1
            j = sd[0]
        else:
            res[t]['sem par no pacote'] += 1
            dif.append(('sem par', t, o['data'], m, v, o.get('resultado'), o['url']))
            continue
    else:
        j = min(cands, key=lambda j: abs((d(j['data']) - d(o['data'])).days))
    usados.add(j['id'])
    res[t]['casados'] += 1
    if j['temporada'] != t:
        res[t]['edição diferente'] += 1
        dif.append(('edição', t, j['temporada'], o['data'], m, v, o['url']))
    if j['data'] and j['data'] != o['data']:
        res[t]['data diferente (±%d)' % TOL] += 1
    gm, gv = o.get('gols_mandante'), o.get('gols_visitante')
    if j['mandante'] != m:
        res[t]['mando trocado'] += 1
        gm, gv = gv, gm
        dif.append(('mando', j['temporada'], j['data'], j['mandante'], j['visitante'], f"{j['gols_mandante']}-{j['gols_visitante']}", o['url']))
    if gm is None:
        res[t]['ogol sem placar'] += 1
        continue
    pp = (j['gols_mandante'], j['gols_visitante'])
    if pp == ('', ''):
        res[t]['pacote sem placar'] += 1
        dif.append(('pacote sem placar', j['temporada'], j['data'], j['mandante'], j['visitante'], j['resultado_especial'], f'ogol {gm}-{gv}', j['observacao'][:80], o['url']))
        continue
    if (int(pp[0]), int(pp[1])) != (gm, gv):
        res[t]['placar diferente'] += 1
        dif.append(('placar', j['temporada'], j['data'], j['mandante'], j['visitante'], f"pacote {pp[0]}-{pp[1]}", f'ogol {gm}-{gv}', j['resultado_especial'], j['observacao'][:80], o['url']))
    else:
        res[t]['placar igual'] += 1
tot = Counter()
for t in sorted(res):
    print('EDICAO', t, dict(res[t]))
    tot.update(res[t])
print('TOTAL', dict(tot))
print('nomes do ogol sem mapa:', semnome.most_common(30))
for x in dif:
    print(*x, sep=' | ')
# jogos do pacote nas edições do ogol que o ogol não tem
eds_og = {o['ed'] for o in og}
falta = Counter(j['temporada'] for j in pj if j['temporada'] in eds_og and j['id'] not in usados)
print('jogos do pacote (nas edições que o ogol tem) sem par no ogol:', dict(sorted(falta.items())))

# diferença de datas (ogol - pacote) por edição, nos casados por par + data (±TOL)
dd = defaultdict(Counter)
for o in og:
    m, v = mapa.get(o.get('mandante')), mapa.get(o.get('visitante'))
    if not m or not v or not o.get('data'):
        continue
    cands = [j for j in idx[frozenset((m, v))] if j['data'] and abs((d(j['data']) - d(o['data'])).days) <= TOL]
    if cands:
        j = min(cands, key=lambda j: abs((d(j['data']) - d(o['data'])).days))
        dd[o['ed']][(d(o['data']) - d(j['data'])).days] += 1
for t in sorted(dd):
    print('datas (ogol - pacote, em dias)', t, dict(sorted(dd[t].items())))
