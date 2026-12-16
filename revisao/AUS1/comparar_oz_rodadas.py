"""Revisão AUS1: jogos do ozfootball de 1996/97 a 2000/01 (páginas RoundNN e Playoff, oz.rodadas) x jogos do pacote (RSSSF).
Casa pelo par (sem mando), separando fase regular e fase final, e pela data mais perto. Saída: revisao/AUS1/comparar_oz_rodadas.txt
Uso (raiz): python -I revisao/AUS1/comparar_oz_rodadas.py"""
import csv, sys
from collections import Counter, defaultdict
from datetime import date
sys.path.insert(0, 'revisao/AUS1')
import oz
from oz_tabelas import nome

PASTAS = {'1996/97': '9697', '1997/98': '9798', '1998/99': '9899', '2000/01': '20002001'}
P = defaultdict(list)
for p in csv.DictReader(open('data/coleta/aus-1/pacote/partidas.csv', encoding='utf-8')):
    P[p['temporada']].append(p)
out, tot = [], Counter()
for tp, pasta in PASTAS.items():
    js = oz.rodadas(pasta)
    usados, c, falta = set(), Counter(), []
    for j in js:
        reg = j['pagina'].startswith('Round')
        m, v = nome(j['mandante'], tp), nome(j['visitante'], tp)
        cands = [p for p in P[tp] if {p['mandante'], p['visitante']} == {m, v} and id(p) not in usados
                 and (p['fase'] == 'Liga') == reg]
        if not cands:
            falta.append(f"{j['data']} {j['pagina']} {m} {j['gm']}-{j['gv']} {v}")
            continue

        def dist(p):
            return abs((date.fromisoformat(p['data']) - date.fromisoformat(j['data'])).days) if p['data'] else 0
        # sem data no pacote (1996/97, 1997/98): o mesmo mando e o mesmo placar primeiro
        p = min(cands, key=lambda p: (dist(p), p['mandante'] != m, (p['gols_mandante'], p['gols_visitante']) != (str(j['gm']), str(j['gv']))))
        usados.add(id(p))
        c['casados'] += 1
        mesmo = p['mandante'] == m
        a, b = (int(p['gols_mandante']), int(p['gols_visitante'])) if mesmo else (int(p['gols_visitante']), int(p['gols_mandante']))
        prob = []
        if (a, b) != (j['gm'], j['gv']):
            prob.append('PLACAR')
        if not mesmo:
            prob.append('MANDO')
        if not p['data']:
            prob.append('SEM_DATA')
        elif dist(p):
            prob.append(f'DATA')
        for k in prob:
            c[k] += 1
        if [k for k in prob if k != 'SEM_DATA']:
            out.append(f"{tp} {'/'.join(prob)}: pacote {p['data'] or '-'} {p['fase']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} "
                       f"{p['visitante']} [{p['resultado_especial']}] | oz {j['data']} {j['pagina']} {m} {j['gm']}-{j['gv']} {v}")
        elif not prob or prob == ['SEM_DATA']:
            c['iguais (placar e mando)'] += 1
    resto = [p for p in P[tp] if id(p) not in usados]
    out.append(f"== {tp}: oz {len(js)}, pacote {len(P[tp])}, {dict(c)}; só no oz {len(falta)}; só no pacote {len(resto)}")
    out += [f'   só no oz: {x}' for x in falta[:12]]
    out += [f"   só no pacote: {p['data']} {p['fase']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}" for p in resto[:12]]
    for k, x in c.items():
        tot[k] += x
open('revisao/AUS1/comparar_oz_rodadas.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
