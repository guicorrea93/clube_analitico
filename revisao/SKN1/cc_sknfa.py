"""Revisão SKN1 (24/12/2026): jogos da skn-1 (pacote) x jogos do site da SKNFA (sknfa.com, SportsPress; liga 19 "Premier
League", 187 "Super Six", 70 "Final 4", 73 "Best of 3"; JSON da API wp-json já no cache data/cache/revisao/SKN1/sknfa_ev_*.json,
baixado por outro revisor do grupo; aqui só leitura). Casa por temporada + par de clubes + data (até 3 dias de diferença);
compara placar, mando e data. Só leitura. Uso (raiz): python -X utf8 -I revisao/SKN1/cc_sknfa.py"""
import csv, glob, html, json, re, sys
from collections import Counter, defaultdict
from datetime import date
TEMP = {9: '2015/16', 10: '2015/16', 78: '2016/17', 85: '2017/18', 178: '2019/20', 188: '2021/22', 189: '2023', 193: '2024',
        194: '2025', 195: '2025/26'}
CL = [(r'saddlers', 'Saddlers United'), (r'spd', 'SPD United'), (r'cayon', 'Cayon Rockets'), (r'st\.? ?peter', "St. Peter's"),
      (r'bath', 'Bath United'), (r'sandy point', 'Sandy Point'), (r'security', 'Security Forces United'),
      (r'hotspur|spurs', 'Garden Hotspurs'), (r'newtown', 'Newtown United'), (r'rivers of living', 'Rivers of Living Water'),
      (r'st\.? ?paul', "St. Paul's United"), (r'conaree', 'Conaree'), (r'old road', 'United Old Road Jets'),
      (r'mantab', 'Mantab'), (r'village', 'Village Superstars'), (r'trafalgar', 'Trafalgar Southstars'),
      (r'dieppe', 'Dieppe Bay Eagles'), (r'lodge', 'Lodge Patriots'), (r'st\.? ?thomas', 'St. Thomas Trinity Strikers')]
def clube(s):
    s = s.lower()
    for rx, n in CL:
        if re.search(rx, s):
            return n
    return None
ev = {}
for f in glob.glob('data/cache/revisao/SKN1/sknfa_ev_*_p*.json'):
    for e in json.load(open(f, encoding='utf-8')):
        ev[e['id']] = e
S = []
semnome = Counter()
for e in ev.values():
    t = TEMP.get(e['seasons'][0] if e['seasons'] else None)
    if not t:
        continue
    tit = html.unescape(e['title']['rendered'])
    partes = re.split(r'\s+vs\.?\s*', tit, flags=re.I)
    if len(partes) != 2:
        semnome[tit] += 1; continue
    a, b = clube(partes[0]), clube(partes[1])
    if not a or not b:
        semnome[tit] += 1; continue
    g = []
    for tid in e['teams'][:2]:
        r = (e.get('results') or {}).get(str(tid)) or {}
        g.append(r.get('goals', ''))
    S.append(dict(t=t, d=e['date'][:10], m=a, v=b, gm=g[0] if len(g) > 0 else '', gv=g[1] if len(g) > 1 else '', liga=e['leagues'], id=e['id']))
P = defaultdict(list)
for j in csv.DictReader(open('data/coleta/skn-1/pacote/partidas.csv', encoding='utf-8')):
    P[(j['temporada'], frozenset((j['mandante'], j['visitante'])))].append(j)
dd = lambda x, y: abs((date.fromisoformat(x) - date.fromisoformat(y)).days)
res = Counter(); ex = defaultdict(list); usados = set()
for s in sorted(S, key=lambda s: s['d']):
    if s['gm'] in ('', None) or s['gv'] in ('', None):
        res['SKNFA sem placar'] += 1; continue
    cands = [j for j in P[(s['t'], frozenset((s['m'], s['v'])))] if j['data'] and j['id'] not in usados and dd(j['data'], s['d']) <= 3]
    if not cands:
        res['não casou'] += 1; ex['não casou'].append((s['t'], s['d'], s['m'], s['gm'], s['gv'], s['v'], s['liga'])); continue
    j = min(cands, key=lambda j: dd(j['data'], s['d']))
    usados.add(j['id'])
    res['casados'] += 1
    if j['mandante'] == s['m']:
        pm, pv = j['gols_mandante'], j['gols_visitante']; mando = True
    else:
        pm, pv = j['gols_visitante'], j['gols_mandante']; mando = False
    res['mando igual' if mando else 'mando trocado'] += 1
    if (pm, pv) == (str(s['gm']), str(s['gv'])):
        res['placar igual'] += 1
    else:
        res['placar diferente'] += 1
        ex['placar diferente'].append((s['t'], j['data'], j['mandante'], j['gols_mandante'], j['gols_visitante'], j['visitante'], j['resultado_especial'], '| SKNFA', s['d'], s['m'], s['gm'], s['gv'], s['v'], s['id']))
    if j['data'] == s['d']:
        res['data igual'] += 1
    else:
        res['data diferente'] += 1
        ex['data diferente'].append((s['t'], j['data'], j['mandante'], j['visitante'], '| SKNFA', s['d']))
print(dict(res))
print('títulos sem clube reconhecido:', dict(semnome))
por_t = Counter(s['t'] for s in S)
cas = Counter(j[0] for j in [(k[0],) for k in []])
print('jogos da SKNFA por temporada:', dict(por_t))
print('jogos do pacote por temporada (das temporadas da SKNFA):', {t: sum(len(v) for k, v in P.items() if k[0] == t) for t in por_t})
for k, v in ex.items():
    print(f'== {k}: {len(v)}')
    for x in v[:80]:
        print('  ', x)
