"""Revisão SKN1 (24/12/2026): resumo do pacote por edição (jogos por fase, linhas da classificação, campeão, vice,
rebaixados, acessos, ajustes, sem data). Só leitura. Uso (raiz): python -I revisao/SKN1/resumo.py <slug>"""
import csv, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'
L = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
J = defaultdict(list)
for j in L('partidas.csv'):
    J[j['temporada']].append(j)
C = defaultdict(list)
for r in L('classificacao_final.csv'):
    C[r['temporada']].append(r)
F = defaultdict(list)
for f in L('fases.csv'):
    F[f['temporada']].append(f)
for e in L('edicoes.csv'):
    t = e['temporada']
    js = J[t]
    fx = Counter(j['fase'] for j in js)
    sd = sum(1 for j in js if not j['data'])
    esp = Counter(j['resultado_especial'] for j in js if j['resultado_especial'])
    sit = Counter(r['situacao'] for r in C[t] if r['situacao'])
    rb = [r['clube'] for r in C[t] if r['situacao'] == 'rebaixado']
    ac = [r['clube'] for r in C[t] if r['situacao'] not in ('', 'rebaixado')]
    aj = [(r['clube'], r['ajuste_pontos']) for r in C[t] if r['ajuste_pontos'] not in ('', '0')]
    print(f"{t} | nc={e['num_clubes']} pv={e['pontos_vitoria']} | C={e['campeao']} V={e['vice']} | jogos={len(js)} {dict(fx)} semdata={sd} esp={dict(esp)} | classif={len(C[t])} {dict(sit)} reb={rb} outros={[(r['clube'], r['situacao']) for r in C[t] if r['situacao'] not in ('', 'rebaixado')]} aj={aj}")
