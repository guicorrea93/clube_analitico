"""Revisão BRPI1/BRAC1 (23/12/2026): em cada fase de pontos corridos (liga), pares que se enfrentam MAIS vezes que o normal da fase
(a moda): sinal de desempate/playoff/final de turno lido dentro da fase de liga (o título da página não virou fase). Só leitura.
Uso (raiz): python -I revisao/BRAC1/pares_extra.py <slug>"""
import csv, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
P = f'data/coleta/{slug}/pacote/'
tipo = {(f['temporada'], f['fase']): f['tipo'] for f in csv.DictReader(open(P + 'fases.csv', encoding='utf-8'))}
g = defaultdict(lambda: defaultdict(list))
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if tipo.get((j['temporada'], j['fase'])) in ('liga', 'grupos'):
        g[(j['temporada'], j['fase'], j['grupo'])][frozenset((j['mandante'], j['visitante']))].append(j)
for (t, f, gr), pares in sorted(g.items()):
    n = Counter(len(v) for v in pares.values())
    moda = n.most_common(1)[0][0]
    for par, js in pares.items():
        if len(js) > moda:
            print(t, f, gr, f'moda {moda}, este par {len(js)}:', '; '.join(f"{j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}{' ' + j['resultado_especial'] if j['resultado_especial'] else ''}" for j in js), sep='\t')
