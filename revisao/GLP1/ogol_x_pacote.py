"""Revisão MTQ1/GLP1 (24/12/2026): jogos do ogol (cache que a coleta baixou só para os escudos, data/cache/ogol-<slug>/*.json)
contra o pacote. Casa por temporada do ogol + par de clubes (sem ordem): 1º pela data (até 10 dias), depois o jogo sem data do
mesmo par na mesma temporada. Diz placar e mando diferentes, jogos do ogol sem par (por temporada) e datas (dias de diferença).
Nomes do ogol -> pacote pela coluna nomes_fonte do clubes.csv (prefixo "ogol:"). Só leitura.
Uso (raiz): python -I revisao/MTQ1/ogol_x_pacote.py <slug>"""
import csv, glob, json, sys
from collections import Counter, defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
# nomes do ogol que a coleta deixou sem clube (GLP1: "USR Sainte-Rose" = USR; "AS Moulienne" = AS Le Moule, de Le Moule)
mapa.update({'USR Sainte-Rose': 'USR', 'AS Moulienne': 'AS Le Moule'} if S == 'glp-1' else {})
eds = json.load(open(f'data/cache/ogol-{S}/edicoes.json', encoding='utf-8'))
temp_pac = [r['temporada'] for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]
def temp_de(ed):
    a = ed['ano_inicio']
    for t in temp_pac:
        if t == str(a) or (len(t) == 7 and t[:4] == str(a)):
            return t
    return f'{a}?'
og = []
for ed in eds:
    try:
        L = json.load(open(f"data/cache/ogol-{S}/{ed['id']}.json", encoding='utf-8'))
    except FileNotFoundError:
        continue
    for g in L:
        og.append({**g, 'temp': temp_de(ed), 'ed_nome': ed['nome']})
pj = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
idx = defaultdict(list)
for j in pj:
    idx[(j['temporada'], frozenset((j['mandante'], j['visitante'])))].append(j)
d = lambda s: date.fromisoformat(s)
res = Counter(); semp = Counter(); usados = set(); linhas = []; dd = defaultdict(Counter); por_t = defaultdict(Counter)
vistos = set()
for o in og:
    if o['id'] in vistos:
        continue
    vistos.add(o['id'])
    m, v = mapa.get(o['mandante']), mapa.get(o['visitante'])
    if not m or not v:
        res['nome do ogol sem mapa'] += 1; linhas.append(('sem nome', o['temp'], o['mandante'], o['visitante'])); continue
    cands = [j for j in idx[(o['temp'], frozenset((m, v)))] if j['id'] not in usados]
    j = None
    if o.get('data'):
        c1 = [x for x in cands if x['data'] and abs((d(x['data']) - d(o['data'])).days) <= 10]
        if c1:
            j = min(c1, key=lambda x: (abs((d(x['data']) - d(o['data'])).days), x['mandante'] != m))
    if j is None:
        c2 = [x for x in cands if not x['data'] and x['gols_mandante'] != '']
        c2.sort(key=lambda x: x['mandante'] != m)
        if c2:
            j = c2[0]; res['casado com jogo sem data'] += 1
    if j is None:
        res['sem par no pacote'] += 1; semp[o['temp']] += 1
        linhas.append(('sem par', o['temp'], o.get('data'), m, v, o.get('gols_mandante'), o.get('gols_visitante'), o.get('url')))
        continue
    usados.add(j['id']); res['casados'] += 1; por_t[o['temp']]['casados'] += 1
    if j['data'] and o.get('data'):
        dd[o['temp']][(d(o['data']) - d(j['data'])).days] += 1
    gm, gv = o.get('gols_mandante'), o.get('gols_visitante')
    if j['mandante'] != m:
        res['mando trocado'] += 1; gm, gv = gv, gm
        linhas.append(('mando', j['temporada'], j['data'] or 's/d', 'r' + j['rodada'], j['mandante'], j['visitante'], f"{j['gols_mandante']}-{j['gols_visitante']}", o.get('url')))
    if gm is None:
        res['ogol sem placar'] += 1; continue
    if j['gols_mandante'] == '':
        res['pacote sem placar'] += 1
        linhas.append(('pacote sem placar', j['temporada'], j['data'] or 's/d', j['mandante'], j['visitante'], j['resultado_especial'], f'ogol {gm}-{gv}', o.get('url'))); continue
    if (int(j['gols_mandante']), int(j['gols_visitante'])) != (gm, gv):
        res['placar diferente'] += 1; por_t[o['temp']]['placar diferente'] += 1
        linhas.append(('placar', j['temporada'], j['data'] or 's/d', 'r' + j['rodada'], j['mandante'], j['visitante'], f"pacote {j['gols_mandante']}-{j['gols_visitante']}", f'ogol {gm}-{gv}', j['resultado_especial'], (j['observacao'] or '')[:80], o.get('url')))
    else:
        res['placar igual'] += 1; por_t[o['temp']]['placar igual'] += 1
print(dict(res))
print('sem par por temporada:', dict(sorted(semp.items())))
for t in sorted(por_t):
    print('casados', t, dict(por_t[t]), 'datas (ogol - pacote, dias):', dict(sorted(dd[t].items())))
for x in linhas:
    if x[0] != 'sem par':
        print(*x, sep=' | ')
for x in linhas:
    if x[0] == 'sem par':
        print(*x, sep=' | ')
