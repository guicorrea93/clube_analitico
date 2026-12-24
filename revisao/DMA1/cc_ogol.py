"""Revisão DMA1 (24/12/2026, revisor cc; cópia de revisao/GRN1/cc_ogol.py; ideia de revisao/LCA1/comparar_ogol.py): jogos do ogol (cache que a coleta baixou e só
usou para os escudos, data/cache/ogol-<slug>/*.json) contra os jogos do pacote. Casa por par de clubes + data (±TOL dias);
diz placar, mando e data diferentes, e o que só um lado tem (por temporada do pacote). Nomes do ogol -> pacote pela coluna
nomes_fonte do clubes.csv (prefixo "ogol:"). Só leitura.
Uso (raiz): python -I revisao/GRN1/cc_ogol.py <slug> [TOL=1]"""
import csv, glob, json, sys
from collections import Counter, defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
TOL = int(sys.argv[2]) if len(sys.argv) > 2 else 1
P = f'data/coleta/{S}/pacote/'
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
og, vistos = [], set()
for f in glob.glob(f'data/cache/ogol-{S}/*.json'):
    for o in json.load(open(f, encoding='utf-8')):
        if o['id'] not in vistos and o.get('data'):
            vistos.add(o['id']); og.append(o)
pj = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
idx = defaultdict(list)
for j in pj:
    if j['data']:
        idx[frozenset((j['mandante'], j['visitante']))].append(j)
d = date.fromisoformat
res, por_t = Counter(), defaultdict(Counter)
semnome = Counter()
usados = set()
for o in sorted(og, key=lambda o: o['data']):
    m, v = mapa.get(o['mandante']), mapa.get(o['visitante'])
    if not m or not v:
        semnome[o['mandante'] if not m else o['visitante']] += 1; continue
    cs = [j for j in idx[frozenset((m, v))] if abs((d(j['data']) - d(o['data'])).days) <= TOL and j['id'] not in usados]
    if not cs:
        res['só no ogol'] += 1
        t = next((t for t, e in eds.items() if e['ano_inicio'] <= o['data'][:4] <= e['ano_fim']), '?')
        por_t[t]['só no ogol'] += 1
        print('SÓ OGOL', t, o['data'], m, 'x', v, o.get('resultado'), o['url']); continue
    j = min(cs, key=lambda j: abs((d(j['data']) - d(o['data'])).days)); usados.add(j['id'])
    t = j['temporada']
    res['casados'] += 1; por_t[t]['casados'] += 1
    gm, gv = o.get('gols_mandante'), o.get('gols_visitante')
    if j['mandante'] != m:
        res['mando trocado'] += 1; gm, gv = gv, gm
    if j['data'] != o['data']:
        res[f"data {(d(o['data']) - d(j['data'])).days:+d}"] += 1
    if gm is None:
        res['ogol sem placar'] += 1; continue
    if (j['gols_mandante'], j['gols_visitante']) == (str(gm), str(gv)):
        res['placar igual'] += 1; por_t[t]['placar igual'] += 1
    else:
        res['placar diferente'] += 1; por_t[t]['placar diferente'] += 1
        print('PLACAR', t, j['data'], j['mandante'], f"{j['gols_mandante']}-{j['gols_visitante']}", j['visitante'], j['resultado_especial'],
              '| ogol', o['data'], o['mandante'], o.get('resultado'), o['visitante'], o['url'], '|', j['observacao'][:70])
print(dict(res))
for t in sorted(por_t):
    print('  ', t, dict(por_t[t]))
print('nomes do ogol sem par no clubes.csv:', semnome.most_common(15))
