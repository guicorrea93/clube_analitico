"""Revisão CHN1: jogos do pacote chn-1 x calendário do transfermarkt (gesamtspielplan CSL; 1994-2001 e 2006-2026; 2020 só a 1ª fase).
Nomes do transfermarkt ligados aos do pacote por temporada, automaticamente (o par mandante/visitante que mais aparece com a
mesma data +-1 e o mesmo placar); depois casa pelo par de clubes (sem mando) e pela data mais perto e diz placar, mando e
data diferentes. Saída: revisao/CHN1/comparar_tm.txt e comparar_tm_nomes.txt
Uso (raiz): python -I revisao/CHN1/comparar_tm.py"""
import csv, sys
from collections import defaultdict, Counter
from datetime import date
from pathlib import Path
sys.path.insert(0, 'revisao/AUS1')
import tm
sys.path.insert(0, 'revisao/CHN1'); from pac import PAC

P = list(csv.DictReader(open(PAC + 'partidas.csv', encoding='utf-8')))
por_tp = defaultdict(list)
for p in P:
    por_tp[p['temporada']].append(p)
def dd(a, b):
    return abs((date.fromisoformat(a) - date.fromisoformat(b)).days)
out, nomes, tot = [], [], defaultdict(int)
MAPAS = {}
for s in range(1993, 2026):
    tp = str(s + 1)
    if tp in ('2002', '2003', '2004', '2005'):
        continue
    js = [j for j in tm.ler(f'data/cache/revisao/CHN1/tm_{s}.html') if j['gm'] is not None]
    pac = por_tp[tp]
    # mapa de nomes
    cnt = defaultdict(Counter)
    for j in js:
        for p in pac:
            if p['data'] and j['data'] and dd(p['data'], j['data']) <= 1 and (int(p['gols_mandante']), int(p['gols_visitante'])) == (j['gm'], j['gv']):
                cnt[j['m']][p['mandante']] += 1; cnt[j['v']][p['visitante']] += 1
            if not p['data']:
                pass
    mapa = {}
    for t, c in cnt.items():
        mapa[t] = c.most_common(1)[0][0]
    # 1998/1999 sem datas no ogol: o pacote tem as da RSSSF; se faltar, mapeia pelo placar só
    for t in {j['m'] for j in js} | {j['v'] for j in js}:
        if t not in mapa:
            mapa[t] = '?' + t
    MAPAS[tp] = mapa
    inv = defaultdict(list)
    for t, c in mapa.items():
        inv[c].append(t)
    nomes.append(f"{tp}: " + '; '.join(f"{t} = {c}" for t, c in sorted(mapa.items())) + ('  REPETIDO: ' + str({c: ts for c, ts in inv.items() if len(ts) > 1}) if any(len(ts) > 1 for ts in inv.values()) else ''))
    usados = set()
    n = ig = dpl = dmd = ddt = 0
    for j in js:
        m, v = mapa[j['m']], mapa[j['v']]
        cands = [p for p in pac if {p['mandante'], p['visitante']} == {m, v} and id(p) not in usados]
        if tp == '2020':
            cands = [p for p in cands if p['fase'] == 'Primeira fase']
        if not cands:
            out.append(f"{tp} sem par no pacote: {j['data']} {m} {j['gm']}-{j['gv']} {v}")
            continue
        p = min(cands, key=lambda p: dd(p['data'], j['data']) if p['data'] and j['data'] else 999)
        usados.add(id(p))
        n += 1
        pm, pv = int(p['gols_mandante']), int(p['gols_visitante'])
        mesmo = p['mandante'] == m
        a, b = (pm, pv) if mesmo else (pv, pm)
        prob = []
        if (a, b) != (j['gm'], j['gv']):
            prob.append('PLACAR'); dpl += 1
        if not mesmo:
            prob.append('MANDO'); dmd += 1
        if p['data'] and j['data'] and p['data'] != j['data']:
            prob.append(f"DATA {(date.fromisoformat(p['data']) - date.fromisoformat(j['data'])).days:+d}"); ddt += 1
        if not p['data']:
            prob.append('SEM DATA NO PACOTE'); ddt += 1
        if prob:
            out.append(f"{tp} {'/'.join(prob)}: pacote {p['data']} {p['mandante']} {pm}-{pv} {p['visitante']} [{p['fonte']}] | tm {j['data']} {m} {j['gm']}-{j['gv']} {v} | obs: {p['observacao'][:100]}")
        else:
            ig += 1
    sobra = [p for p in pac if id(p) not in usados and (tp != '2020' or p['fase'] == 'Primeira fase')]
    for p in sobra:
        out.append(f"{tp} só no pacote: {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}")
    out.append(f"== {tp}: tm {len(js)} jogos, pacote {len(pac)}, casados {n}, iguais {ig}, placar {dpl}, mando {dmd}, data {ddt}")
    for k, x in (('tm', len(js)), ('casados', n), ('iguais', ig), ('placar', dpl), ('mando', dmd), ('data', ddt)):
        tot[k] += x
out.append(f"TOTAL {dict(tot)}")
Path('revisao/CHN1/comparar_tm.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
import json; Path('revisao/CHN1/tm_mapa.json').write_text(json.dumps(MAPAS, ensure_ascii=False, indent=0), encoding='utf-8')
Path('revisao/CHN1/comparar_tm_nomes.txt').write_text('\n'.join(nomes) + '\n', encoding='utf-8')
print('\n'.join(l for l in out if l.startswith(('==', 'TOTAL'))))
