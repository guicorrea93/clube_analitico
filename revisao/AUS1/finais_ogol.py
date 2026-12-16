"""Revisão AUS1: jogos da fase final do pacote (que vêm da RSSSF) x os jogos de fase final do ogol que a coleta baixou
(data/coleta/aus-1/ogol/*.json, fases "SF", "F", "FP", "POff", "A", só leitura), nas temporadas da A-League e de 1977 a
1983. Casa pelo par (sem mando) e data mais perto. Saída: revisao/AUS1/finais_ogol.txt
Uso (raiz): python -I revisao/AUS1/finais_ogol.py"""
import csv, glob, json, sys
from collections import Counter
from datetime import date
sys.path.insert(1, 'coleta/aus-1')
from clubes_aus import clube

og = []
for f in glob.glob('data/coleta/aus-1/ogol/*.json'):
    try:
        d = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    if isinstance(d, list):
        og += [j for j in d if j.get('fase') in ('SF', 'F', 'FP', 'POff', 'A', None) and j.get('data', '0000')[:4] != '0000']
P = [p for p in csv.DictReader(open('data/coleta/aus-1/pacote/partidas.csv', encoding='utf-8'))
     if p['fase'] not in ('Liga', 'Grupo do título') and p['data'] and p['data'] >= '2005-08-01']


def tp_de(d):
    a, m = int(d[:4]), int(d[5:7])
    ini = a if m >= 7 else a - 1
    return f'{ini}/{str(ini + 1)[2:]}'


out, c = [], Counter()
for p in P:
    cands = []
    for j in og:
        try:
            m, v = clube(j['mandante'], tp_de(j['data'])), clube(j['visitante'], tp_de(j['data']))
        except StopIteration:
            continue
        if {m, v} == {p['mandante'], p['visitante']}:
            dd = abs((date.fromisoformat(j['data']) - date.fromisoformat(p['data'])).days)
            if dd <= 3:
                cands.append((dd, j, m))
    if not cands:
        c['sem par no ogol'] += 1
        out.append(f"sem par: {p['temporada']} {p['data']} {p['fase']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}")
        continue
    dd, j, m = min(cands, key=lambda x: x[0])
    mesmo = m == p['mandante']
    a, b = (j['gols_mandante'], j['gols_visitante']) if mesmo else (j['gols_visitante'], j['gols_mandante'])
    prob = [k for k, ok in (('PLACAR', (a, b) == (int(p['gols_mandante']), int(p['gols_visitante']))), ('MANDO', mesmo),
                            ('DATA', dd == 0)) if not ok]
    c['casados'] += 1
    c['iguais'] += not prob
    for k in prob:
        c[k] += 1
    if prob:
        out.append(f"{'/'.join(prob)}: {p['temporada']} {p['fase']} pacote {p['data']} {p['mandante']} {p['gols_mandante']}-"
                   f"{p['gols_visitante']} {p['visitante']} | ogol {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}")
out.append(f'TOTAL fase final A-League no pacote {len(P)}: {dict(c)}')
open('revisao/AUS1/finais_ogol.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
