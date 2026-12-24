"""Revisão SKN1/BER1/BRB1 (24/12/2026): para cada par de edições seguidas com classificação de mais de 2 clubes, quem sai
(sem marca de rebaixado) e quem entra; e quem é marcado rebaixado e joga a edição seguinte. Só leitura (pista, não prova:
"rebaixado = ausente no ano seguinte" não vale). Uso (raiz): python -I revisao/SKN1/cc_sobe_desce.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'
ed = [e['temporada'] for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))]
C = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    C[r['temporada']][r['clube']] = r
J = defaultdict(set)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    J[j['temporada']] |= {j['mandante'], j['visitante']}
for a, b in zip(ed, ed[1:]):
    ca, cb = set(C[a]) | J[a], set(C[b]) | J[b]
    if len(ca) <= 2 or len(cb) <= 2:
        continue
    rb = {c for c, r in C[a].items() if r['situacao'] == 'rebaixado'}
    sai = ca - cb
    print(f"{a} -> {b}: rebaixados {sorted(rb)} | saem sem marca {sorted(sai - rb)} | marcados e jogam {b}: {sorted(rb & cb)} | entram {sorted(cb - ca)}")
