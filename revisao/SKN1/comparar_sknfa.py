"""Revisão SKN1 (24/12/2026): jogos do pacote da skn-1 x os jogos do site da federação (SKNFA, SportsPress, API
https://sknfa.com/wp-json/sportspress/v2/events?leagues=<19|70|73|187>; cache data/cache/revisao/SKN1/sknfa_ev_*.json).
Casa por temporada + par de clubes + data (até 5 dias). Compara placar e mando. Só leitura.
Uso (raiz): python -I revisao/SKN1/comparar_sknfa.py [-v]"""
import csv, glob, json, sys
from collections import Counter, defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
V = '-v' in sys.argv
C = 'data/cache/revisao/SKN1/'
TIME = {154: "St. Paul's United", 152: 'Newtown United', 150: "St. Peter's", 148: 'Bath United', 146: 'Cayon Rockets',
        144: 'SPD/Saddlers', 142: 'Garden Hotspurs', 138: 'Village Superstars', 136: 'Conaree', 134: 'Rivers of Living Water',
        5554: 'Molineux', 5553: 'Security Forces United', 5549: 'Lodge Patriots', 5547: 'Sandy Point', 5546: 'Mantab',
        5545: 'St. Thomas Trinity Strikers', 5544: 'United Old Road Jets', 5543: 'Dieppe Bay Eagles', 5540: 'Challengers United', 5548: 'Trafalgar Southstars'}  # 5548 hoje se chama "CIBC Village Galaxy" no site
TEMP = {9: '2015/16', 10: '2015/16', 78: '2016/17', 85: '2017/18', 178: '2019/20', 188: '2021/22', 189: '2023', 193: '2024',
        194: '2025', 195: '2025/26'}
LIGA = {19: 'Premier League', 70: 'Final 4', 73: 'Best of 3', 187: 'Super Six'}
norm = lambda c: 'SPD/Saddlers' if c in ('SPD United', 'Saddlers United') else c
d = lambda s: date.fromisoformat(s[:10])
P = defaultdict(list)
for j in csv.DictReader(open('data/coleta/skn-1/pacote/partidas.csv', encoding='utf-8')):
    P[j['temporada']].append(j)
ev = []
for f in glob.glob(C + 'sknfa_ev_*_p*.json'):
    ev += json.load(open(f, encoding='utf-8'))
res = Counter(); usados = set(); por_temp = Counter(); difs = []
sem_par = []
for e in sorted(ev, key=lambda e: e['date']):
    t = TEMP.get((e['seasons'] or [0])[0])
    if len(e['teams']) > 2 and len(set(e['teams'])) == 2:   # 2015/16 a 2017/18: a API repete o par 4 vezes
        e['teams'] = e['teams'][:2]; e['main_results'] = (e.get('main_results') or [])[:2]
    if not t or len(e['teams']) != 2:
        continue
    a, b = (TIME.get(x, f'?{x}') for x in e['teams'])
    # gols pelo "results" de cada clube (gol em branco com resultado = 0: o main_results repete o do outro clube; ex. 6592)
    rs = e.get('results') or {}
    mr = []
    for x in e['teams']:
        r = rs.get(str(x)) or {}
        g = r.get('goals')
        mr.append(g if g not in (None, '') else ('0' if r.get('outcome') else ''))
    if len(mr) != 2 or '' in mr:
        res['SKNFA sem placar'] += 1; continue
    ga, gb = int(mr[0]), int(mr[1])
    cands = [j for j in P[t] if j['id'] not in usados and {norm(j['mandante']), norm(j['visitante'])} == {a, b}
             and j['data'] and abs((d(j['data']) - d(e['date'])).days) <= 5]
    if not cands:
        sem_par.append(f"{t} {e['date'][:10]} {a} {ga}-{gb} {b} [{LIGA.get(e['leagues'][0])}] (id {e['id']})")
        res['sem par no pacote'] += 1; continue
    j = min(cands, key=lambda j: abs((d(j['data']) - d(e['date'])).days))
    usados.add(j['id'])
    por_temp[t] += 1
    mesmo = norm(j['mandante']) == a
    pm, pv = (ga, gb) if mesmo else (gb, ga)
    gm, gv = j['gols_mandante'], j['gols_visitante']
    dd = (d(j['data']) - d(e['date'])).days
    res['casados'] += 1
    res['mesmo mando'] += mesmo
    res['mesma data'] += dd == 0
    if gm == '':
        res['pacote sem placar (' + j['resultado_especial'] + ')'] += 1
        difs.append(f"SEM PLACAR {t} {j['data']} {j['mandante']} x {j['visitante']} [{j['resultado_especial']}; {j['observacao'][:60]}] | SKNFA {e['date'][:10]} {a} {ga}-{gb} {b} (id {e['id']})")
    elif (int(gm), int(gv)) == (pm, pv):
        res['mesmo placar'] += 1
    else:
        res['placar diferente'] += 1
        difs.append(f"PLACAR {t} {j['data']} {j['mandante']} {gm}-{gv} {j['visitante']} {j['resultado_especial']} {j['observacao'][:50]} | SKNFA {e['date'][:10]} {a} {ga}-{gb} {b} [{LIGA.get(e['leagues'][0])}] (id {e['id']})")
    if dd and V:
        difs.append(f"DATA {dd:+d} {t} {j['data']} {j['mandante']} x {j['visitante']} | SKNFA {e['date'][:10]}")
print(dict(res)); print('casados por temporada:', dict(sorted(por_temp.items())))
tot = {t: len([j for j in P[t]]) for t in por_temp}
print('jogos do pacote nessas temporadas:', tot)
print('\n'.join(difs))
print('--- SKNFA sem par no pacote:', len(sem_par)); print('\n'.join(sem_par))
