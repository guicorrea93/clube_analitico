"""Revisão NZLC (23/12/2026): clubes do pacote da nzl-copa que parecem juntar homônimos de regiões diferentes:
(1) nomes de fonte com sufixos de região diferentes ("(Ak)" e "(Wi)", "(Well.)" e sem sufixo...);
(2) o mesmo clube em eliminatórias de duas regiões no mesmo ano (coluna grupo);
(3) o mesmo clube em dois confrontos diferentes na mesma fase (varredura_copa.py).
Só leitura. Uso (raiz): python -I revisao/NZLC/homonimos.py"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/nzl-copa/pacote/'
SUF_IGUAL = {'auckland': 'ak', 'ak': 'ak', 'wellington': 'well', 'well.': 'well', 'wgtn': 'well', 'sun': 'ak', 'north shore': 'ak'}
print('== (1) sufixos de região diferentes nos nomes de fonte')
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    sufs = defaultdict(set)
    for x in r['nomes_fonte'].split('|'):
        p = x.split(':')
        if len(p) < 3:
            continue
        m = re.search(r'\(([^)]*)\)\s*$', p[1])
        s = m.group(1).strip().lower() if m else ''
        if re.search(r'aet|pen|at |soccer|replay|\d', s):
            continue
        sufs[SUF_IGUAL.get(s, s)].add(p[2])
    if len([s for s in sufs if s]) > 1:
        print(f"  {r['clube']}: " + '; '.join(f"'{s}' {sorted(v)}" for s, v in sufs.items()))
print('== (2) mesmo clube em eliminatórias de duas regiões no mesmo ano')
reg = defaultdict(lambda: defaultdict(list))
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['grupo'] and int(j['temporada']) >= 1965:
        for c in (j['mandante'], j['visitante']):
            reg[(j['temporada'], c)][j['grupo']].append(j['id'])
for (a, c), g in sorted(reg.items()):
    if len(g) > 1:
        print(f'  {a} {c}: ' + '; '.join(f'{k} {v}' for k, v in g.items()))
