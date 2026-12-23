"""Revisão BRPI1/BRAC1 (23/12/2026): confere a ordem da classificação final pela D-02 (fase alcançada; depois a campanha toda):
para cada edição com mais de uma fase, a última fase (pela ordem de fases.csv) que cada clube jogou, e os casos em que um
clube que foi mais longe está ABAIXO de um que parou antes (sem contar Desempate). Só leitura.
Uso (raiz): python -I revisao/BRPI1/fase_alcancada.py <slug>"""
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
    o = ordem[j['temporada']].get(j['fase'], 0)
    if j['fase'].startswith('Desempate'):
        continue
    for c in (j['mandante'], j['visitante']):
        alc[j['temporada']][c] = max(alc[j['temporada']].get(c, 0), o)
cf = defaultdict(list)
for r in L('classificacao_final.csv'):
    cf[r['temporada']].append(r)
inv = {t: {v: k for k, v in d.items()} for t, d in ordem.items()}
for t, tab in cf.items():
    if len(ordem[t]) < 2:
        continue
    tab.sort(key=lambda r: int(r['posicao']))
    for i, a in enumerate(tab):
        for b in tab[i + 1:]:
            fa, fb = alc[t].get(a['clube'], 0), alc[t].get(b['clube'], 0)
            if fb > fa:
                print(t, f"{a['posicao']}º {a['clube']} (até '{inv[t].get(fa)}', {a['pontos']} pts) acima de {b['posicao']}º {b['clube']} (até '{inv[t].get(fb)}', {b['pontos']} pts)", sep='\t')
