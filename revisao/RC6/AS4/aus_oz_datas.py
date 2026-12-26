"""RC6/AS4: AUS1-032, AUS1-031 e D-228 na aus-1 (1998/99 a 2001/02): data e mando do pacote atual x páginas de rodada do
ozfootball (data/coleta/aus-1/ozfootball/, as mesmas da coleta) e x o cabeçalho da RSSSF (observação "data entre").
Usa o leitor da 1ª revisão (revisao/AUS1/oz.py). Uso: python -I revisao/RC6/AS4/aus_oz_datas.py
"""
import csv, sys, re
from collections import Counter, defaultdict
from datetime import date
sys.path.insert(0, 'revisao/AUS1')
sys.stdout.reconfigure(encoding='utf-8')
import oz
oz.CACHE = 'data/coleta/aus-1/ozfootball/'
from oz_tabelas import nome

PASTAS = {'1998/99': '9899', '1999/00': '19992000', '2000/01': '20002001', '2001/02': '20012002', '1996/97': '9697',
          '1997/98': '9798'}
P = defaultdict(list)
for p in csv.DictReader(open('data/coleta/aus-1/pacote/partidas.csv', encoding='utf-8')):
    P[p['temporada']].append(p)
out = []
for tp, pasta in PASTAS.items():
    js = oz.rodadas(pasta)
    if not js:
        out.append(f'== {tp}: sem páginas de rodada do ozfootball'); continue
    usados, c = set(), Counter()
    for j in js:
        reg = j['pagina'].startswith('Round')
        m, v = nome(j['mandante'], tp), nome(j['visitante'], tp)
        m = m.replace('Falcons 2000', 'Eastern Pride'); v = v.replace('Falcons 2000', 'Eastern Pride')
        cands = [p for p in P[tp] if {p['mandante'], p['visitante']} == {m, v} and id(p) not in usados
                 and (p['fase'] == 'Liga') == reg]
        if not cands:
            c['só no oz'] += 1; continue
        rod = re.sub(r'\D', '', j['pagina'])
        def k(p):
            r = (p['rodada'] != str(int(rod))) if rod and p['rodada'] else 0
            d = abs((date.fromisoformat(p['data']) - date.fromisoformat(j['data'])).days) if p['data'] else 0
            return (r, d)
        p = min(cands, key=k)
        usados.add(id(p)); c['casados'] += 1
        if p['mandante'] != m:
            c['mando diferente'] += 1
            out.append(f"{tp} MANDO: pacote {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | oz {m} {j['gm']}-{j['gv']} {v} ({j['pagina']})")
        if not p['data']:
            mm = re.search(r'data entre[^;)]*', p['observacao'])
            c['sem data'] += 1
            out.append(f"{tp} SEM DATA: {p['rodada']} {p['mandante']}-{p['visitante']} | oz {j['data']} | {mm.group(0) if mm else p['observacao'][:60]}")
        elif p['data'] != j['data']:
            c['data diferente'] += 1
            out.append(f"{tp} DATA: pacote {p['data']} {p['rodada']} {p['mandante']}-{p['visitante']} | oz {j['data']} ({j['pagina']}) | {p['observacao'][:80]}")
        else:
            c['data igual'] += 1
    out.append(f'== {tp}: oz {len(js)} jogos; {dict(c)}')
open('revisao/RC6/AS4/aus_oz_datas.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(x for x in out if x.startswith('==')))
