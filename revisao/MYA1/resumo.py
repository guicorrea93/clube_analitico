"""Revisão AS24 (02/01/2027): resumo por edição do PACOTE extraído do commit (git show) numa pasta: jogos, campeão, vice,
rebaixados e situações. Só leitura. Uso (raiz): python -I revisao/<P>/resumo.py <pasta do pacote>"""
import csv, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
eds = ler('edicoes.csv'); js = defaultdict(list); cf = defaultdict(list)
for j in ler('partidas.csv'): js[j['temporada']].append(j)
for r in ler('classificacao_final.csv'): cf[r['temporada']].append(r)
sit = Counter()
for e in eds:
    t = e['temporada']; tab = sorted(cf[t], key=lambda r: int(r['posicao']))
    for r in tab: sit[r['situacao']] += 1
    reb = [f"{r['posicao']}.{r['clube']}" for r in tab if 'rebaix' in r['situacao']]
    out = [f"{r['posicao']}.{r['clube']}({r['situacao']})" for r in tab if r['situacao'] not in ('', 'campeao', 'rebaixado')]
    print(f"{t} | j={len(js[t])} nc={e['num_clubes']} cf={len(tab)} pv={e['pontos_vitoria']} | C={e['campeao']} V={e['vice']} co={e['co_campeao']} | REB={reb} | outras={out}")
print(sit)
print('== clubes que saem sem a marca de rebaixado (edição seguinte com classificação) e rebaixados que jogam a seguinte')
ts = [e['temporada'] for e in eds if cf[e['temporada']]]
for a, b in zip(ts, ts[1:]):
    A = {r['clube']: r for r in cf[a]}; B = {r['clube'] for r in cf[b]}
    sai = [f"{r['posicao']}.{c}" for c, r in A.items() if c not in B and 'rebaix' not in r['situacao']]
    volta = [f"{r['posicao']}.{c}" for c, r in A.items() if c in B and 'rebaix' in r['situacao']]
    if sai or volta: print(f"{a} -> {b}: saem sem marca {sai}; rebaixados que jogam {b}: {volta}")
