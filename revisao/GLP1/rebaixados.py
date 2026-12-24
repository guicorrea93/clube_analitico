"""Revisão MTQ1/GLP1 (24/12/2026): rebaixados do pacote contra a edição seguinte. (1) marcado rebaixado e na 1ª divisão no
ano seguinte; (2) na classificação completa, ausente da edição seguinte (também completa) e sem a marca: queda que falta ou
desistência; (3) quem entra (promovido). Só leitura. Uso (raiz): python -I revisao/MTQ1/rebaixados.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'
eds = [r['temporada'] for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]
cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = r
jog = defaultdict(set)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    jog[j['temporada']] |= {j['mandante'], j['visitante']}
def clubes(t):
    return set(cf[t]) | jog[t]
def completa(t, n=8):
    return len(cf[t]) >= n
for a, b in zip(eds, eds[1:]):
    if not cf[a]:
        continue
    reb = {c for c, r in cf[a].items() if r['situacao'] == 'rebaixado'}
    prox = clubes(b)
    for c in sorted(reb & prox):
        print(f'{a} -> {b}: MARCADO REBAIXADO E JOGA {b}: {c} ({cf[a][c]["posicao"]}º)')
    if completa(a) and completa(b):
        for c in sorted(set(cf[a]) - prox - reb):
            print(f'{a} -> {b}: sai sem marca: {c} ({cf[a][c]["posicao"]}º de {len(cf[a])}; {cf[a][c]["observacao"][:70]})')
        ent = sorted(prox - set(cf[a]) - jog[a])
        print(f'{a} -> {b}: rebaixados {len(reb)} {sorted(reb)} | entram {len(ent)} {ent}')
