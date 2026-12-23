"""D-02 na classificação final do pacote: para cada par de vizinhos, a fase alcançada (maior ordem de fases.csv em que o
clube jogou) e os pontos da campanha toda. Marca: (1) o de baixo alcançou fase mais adiante; (2) mesma fase alcançada,
fase de mata-mata, e o de baixo tem mais pontos na campanha (o defeito RC5-014). Vale também para pares não vizinhos
dentro do mesmo grupo de fase alcançada. Uso (raiz): python -I revisao/BRES1/ordem_d02.py <slug>"""
import os, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(__file__))
from comum import pacote

SLUG = sys.argv[1]
ordem = defaultdict(dict)
tipo = defaultdict(dict)
for f in pacote(SLUG, 'fases.csv'):
    ordem[f['temporada']][f['fase']] = int(f['ordem'])
    tipo[f['temporada']][f['fase']] = f['tipo']
alc = defaultdict(lambda: defaultdict(int))
for j in pacote(SLUG, 'partidas.csv'):
    t = j['temporada']
    o = ordem[t].get(j['fase'], 0)
    if 'rebaixamento' in j['fase'].lower() or 'desempate' in j['fase'].lower() or 'repescagem' in j['fase'].lower():
        continue
    for c in (j['mandante'], j['visitante']):
        alc[t][c] = max(alc[t][c], o)
cf = defaultdict(list)
for r in pacote(SLUG, 'classificacao_final.csv'):
    cf[r['temporada']].append(r)
nome_fase = {t: {v: k for k, v in d.items()} for t, d in ordem.items()}
for t, tab in cf.items():
    tab.sort(key=lambda r: int(r['posicao']))
    for i, a in enumerate(tab):
        for b in tab[i + 1:]:
            fa, fb = alc[t][a['clube']], alc[t][b['clube']]
            if fb > fa and b['situacao'] != 'rebaixado':
                print(f"{SLUG}\t{t}\tFASE\t{a['posicao']}º {a['clube']} (até {nome_fase[t].get(fa)}) acima de {b['posicao']}º {b['clube']} (até {nome_fase[t].get(fb)})")
            elif fa == fb and fa and tipo[t].get(nome_fase[t].get(fa)) == 'mata_mata' and int(b['pontos']) > int(a['pontos']) \
                    and a['situacao'] not in ('campeao', 'vice'):
                print(f"{SLUG}\t{t}\tPONTOS\t{a['posicao']}º {a['clube']} {a['pontos']} pts acima de {b['posicao']}º {b['clube']} {b['pontos']} pts (os dois até {nome_fase[t].get(fa)})")
