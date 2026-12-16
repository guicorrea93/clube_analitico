"""Revisão AUS1: jogos da fase regular da A-League no pacote x calendário do transfermarkt (gesamtspielplan, AUS1), 2005/06 a
2025/26 (2007/08: o transfermarkt só tem 12 jogos). Casa pelo par de clubes (sem mando) e pela data mais perto; diz placar,
mando e data diferentes. Saída: revisao/AUS1/comparar_tm.txt
Uso (raiz): python -I revisao/AUS1/comparar_tm.py"""
import csv, sys
from collections import defaultdict
from datetime import date
from pathlib import Path
sys.path.insert(0, 'revisao/AUS1')
import tm

NOME = {'Newcastle United Jets': 'Newcastle Jets', 'Melbourne City FC': 'Melbourne City', 'Melbourne Heart FC': 'Melbourne City',
        'Western United FC (- 2026)': 'Western United de Melbourne', 'Northern Fury FC': 'North Queensland Fury',
        'New Zealand Knights FC (2004 - 2007)': 'New Zealand Knights'}
P = [p for p in csv.DictReader(open('data/coleta/aus-1/pacote/partidas.csv', encoding='utf-8')) if p['fase'] == 'Liga']
por_tp = defaultdict(list)
for p in P:
    por_tp[p['temporada']].append(p)
out, tot = [], defaultdict(int)
for s in range(2005, 2026):
    tp = f"{s}/{str(s + 1)[2:]}"
    js = tm.ler(f'data/cache/revisao/AUS1/tm_{s}.html')
    pac = por_tp[tp]
    usados = set()
    n = ig = dpl = dmd = ddt = 0
    for j in js:
        if j['gm'] is None:
            continue
        m, v = NOME.get(j['m'], j['m']), NOME.get(j['v'], j['v'])
        cands = [p for p in pac if {p['mandante'], p['visitante']} == {m, v} and id(p) not in usados and p['data']]
        if not cands:
            out.append(f"{tp} sem par no pacote: {j['data']} {m} {j['gm']}-{j['gv']} {v}")
            continue
        p = min(cands, key=lambda p: abs((date.fromisoformat(p['data']) - date.fromisoformat(j['data'])).days))
        usados.add(id(p))
        n += 1
        pm, pv = int(p['gols_mandante']), int(p['gols_visitante'])
        mesmo = p['mandante'] == m
        a, b = (pm, pv) if mesmo else (pv, pm)
        dias = (date.fromisoformat(p['data']) - date.fromisoformat(j['data'])).days
        prob = []
        if (a, b) != (j['gm'], j['gv']):
            prob.append('PLACAR'); dpl += 1
        if not mesmo:
            prob.append('MANDO'); dmd += 1
        if dias:
            prob.append(f'DATA {dias:+d}'); ddt += 1
        if prob:
            out.append(f"{tp} {'/'.join(prob)}: pacote {p['data']} {p['mandante']} {pm}-{pv} {p['visitante']} | tm {j['data']} {m} {j['gm']}-{j['gv']} {v} | pacote obs: {p['observacao'][:90]}")
        else:
            ig += 1
    out.append(f"== {tp}: tm {len(js)} jogos, pacote {len(pac)}, casados {n}, iguais {ig}, placar {dpl}, mando {dmd}, data {ddt}")
    for k, x in (('tm', len(js)), ('casados', n), ('iguais', ig), ('placar', dpl), ('mando', dmd), ('data', ddt)):
        tot[k] += x
out.append(f"TOTAL {dict(tot)}")
Path('revisao/AUS1/comparar_tm.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(l for l in out if l.startswith(('==', 'TOTAL'))))
