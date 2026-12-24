"""Revisão GRN1 (24/12/2026): rebaixados e acessos pela presença na edição seguinte (pacote). Para cada par de edições
seguidas com classificação completa: quem saiu sem a marca de rebaixado, quem tem a marca e joga a seguinte, e quem entrou.
Só leitura. Uso (raiz): python -I revisao/GRN1/sobe_desce.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'
E = list(csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')))
C = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    C[r['temporada']].append(r)
J = defaultdict(set)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    J[j['temporada']] |= {j['mandante'], j['visitante']}
ts = [e['temporada'] for e in E]
for a, b in zip(ts, ts[1:]):
    ca = {r['clube'] for r in C[a]} | J[a]
    cb = {r['clube'] for r in C[b]} | J[b]
    if len(ca) < 4 or len(cb) < 4:
        continue
    reb = {r['clube'] for r in C[a] if r['situacao'] == 'rebaixado'}
    sai = ca - cb
    print(f'{a} -> {b}: saíram sem marca {sorted(sai - reb)} | marcados que jogam a seguinte {sorted(reb & cb)} | '
          f'marcados {sorted(reb)} | entraram {sorted(cb - ca)}')
