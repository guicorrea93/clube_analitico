"""Revisão BRPI1/BRAC1 (23/12/2026): D-02 (RC5-014): entre os clubes que pararam na MESMA fase (a última fase que jogaram,
pela ordem de fases.csv), a ordem deve ser pelos pontos da campanha toda. Lista as inversões (clube com mais pontos no total
abaixo de outro da mesma fase). Só leitura. Uso (raiz): python -I revisao/BRAC1/d02_campanha.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
P = f'data/coleta/{slug}/pacote/'
L = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
ordem = defaultdict(dict)
for f in L('fases.csv'):
    ordem[f['temporada']][f['fase']] = int(f['ordem'])
alc = defaultdict(dict)
for j in L('partidas.csv'):
    if j['fase'].startswith('Desempate'):
        continue
    o = ordem[j['temporada']].get(j['fase'], 0)
    for c in (j['mandante'], j['visitante']):
        alc[j['temporada']][c] = max(alc[j['temporada']].get(c, 0), o)
cf = defaultdict(list)
for r in L('classificacao_final.csv'):
    cf[r['temporada']].append(r)
n = 0
for t, tab in cf.items():
    if len(ordem[t]) < 2:
        continue
    tab.sort(key=lambda r: int(r['posicao']))
    for i, a in enumerate(tab):
        for b in tab[i + 1:]:
            if a['situacao'] in ('campeao', 'vice') or not a['pontos'] or not b['pontos']:
                continue
            if alc[t].get(a['clube']) == alc[t].get(b['clube']) and int(b['pontos']) > int(a['pontos']):
                n += 1
                print(t, f"{a['posicao']}º {a['clube']} {a['pontos']} pts acima de {b['posicao']}º {b['clube']} {b['pontos']} pts (os dois até a fase {alc[t].get(a['clube'])})", sep='\t')
print('# inversões:', n, file=sys.stderr)
