"""Revisão CHN1: clube com dois jogos a menos de 3 dias um do outro no pacote (commit eaf5088a): sinal de data errada.
Saída: revisao/CHN1/dias_seguidos.txt.  Uso (raiz): python -I revisao/CHN1/dias_seguidos.py"""
import csv, sys
from collections import defaultdict
from datetime import date
from pathlib import Path
sys.path.insert(0, 'revisao/CHN1'); from pac import PAC
P = [p for p in csv.DictReader(open(PAC + 'partidas.csv', encoding='utf-8')) if p['data']]
por = defaultdict(list)
for p in P:
    for c in (p['mandante'], p['visitante']):
        por[(p['temporada'], c)].append(p)
out = []
for (tp, c), js in sorted(por.items()):
    js.sort(key=lambda p: p['data'])
    for a, b in zip(js, js[1:]):
        d = (date.fromisoformat(b['data']) - date.fromisoformat(a['data'])).days
        if d < 2:
            out.append(f"{tp} {c}: {a['data']} {a['mandante']} {a['gols_mandante']}-{a['gols_visitante']} {a['visitante']} | {b['data']} {b['mandante']} {b['gols_mandante']}-{b['gols_visitante']} {b['visitante']} ({d} dia)")
Path('revisao/CHN1/dias_seguidos.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out)); print(len(out))
