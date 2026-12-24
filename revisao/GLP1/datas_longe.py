"""Revisão MTQ1/GLP1 (24/12/2026): jogos do ogol cujo par (mesma temporada, mesmo mando) está no pacote com a data a mais de
10 dias (ou sem data). Mostra a data do pacote, a do ogol, a rodada e o placar dos dois, para achar data herdada de cabeçalho.
Só leitura. Uso (raiz): python -I revisao/MTQ1/datas_longe.py <slug>"""
import csv, json, sys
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
mapa.update({'USR Sainte-Rose': 'USR', 'AS Moulienne': 'AS Le Moule'} if S == 'glp-1' else {})
eds = json.load(open(f'data/cache/ogol-{S}/edicoes.json', encoding='utf-8'))
tp = [r['temporada'] for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]
pj = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
idx = defaultdict(list)
for j in pj:
    idx[(j['temporada'], j['mandante'], j['visitante'])].append(j)
d = lambda s: date.fromisoformat(s)
cont = Counter()
for ed in eds:
    t = next((x for x in tp if x[:4] == str(ed['ano_inicio'])), None)
    try:
        L = json.load(open(f"data/cache/ogol-{S}/{ed['id']}.json", encoding='utf-8'))
    except FileNotFoundError:
        continue
    for o in L:
        m, v = mapa.get(o['mandante']), mapa.get(o['visitante'])
        if not (t and m and v and o.get('data')):
            continue
        js = idx.get((t, m, v), [])
        if len(js) != 1:
            continue
        j = js[0]
        if j['data'] and abs((d(j['data']) - d(o['data'])).days) <= 10:
            continue
        cont[(t, j['rodada'])] += 1
        print(t, 'r' + j['rodada'], m, 'x', v, '| pacote', j['data'] or 's/d', f"{j['gols_mandante']}-{j['gols_visitante']}", '| ogol', o['data'], f"{o.get('gols_mandante')}-{o.get('gols_visitante')}", '|', (j['observacao'] or '')[:60], '|', j['fonte_id'])
print(sorted(cont.items()))
