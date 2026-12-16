"""Revisão MTN1 (cópia de revisao/GUI1): rebaixados do pacote mtn-1 x a edição seguinte x as linhas da página com "elegat", "reprieve",
"exclu", "withdr", "dissolv", "promot", "relégu". Só leitura. Uso (raiz): python -I revisao/MTN1/rebaixados.py <pasta_txt>
(pasta com o texto das páginas, gerado por revisao/MTN1/despejar.py)."""
import csv, sys, os, re
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/mtn-1/pacote/'
TXT = sys.argv[1]
eds = list(csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')))
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
jog = defaultdict(set)
for r in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    jog[r['temporada']] |= {r['mandante'], r['visitante']}
PAG = {}
for r in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    PAG.setdefault(r['temporada'], r['fonte_id'].split(':')[1])
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    m = re.search(r'\((guinea\w+)', r['fonte'])
    if m: PAG.setdefault(r['temporada'], m.group(1))
RE = re.compile(r'elegat|reprie|exclu|withdr|dissolv|promot|relégu|disqualif|expelled', re.I)
ts = [e['temporada'] for e in eds]
for i, t in enumerate(ts):
    if i < ts.index('2000'):
        continue
    clubs = {r['clube'] for r in cf[t]} | jog[t]
    seg = ts[i + 1] if i + 1 < len(ts) else None
    nseg = ({r['clube'] for r in cf[seg]} | jog[seg]) if seg else set()
    reb = [r['clube'] for r in cf[t] if r['situacao'] == 'rebaixado']
    sumiu = sorted(clubs - nseg) if seg and len(nseg) > 3 else []
    novos = sorted(nseg - clubs) if seg and len(nseg) > 3 else []
    print(f'== {t}  rebaixados no pacote: {reb}')
    print(f'   não jogam {seg}: {sumiu}')
    print(f'   novos em {seg}: {novos}')
    pag = PAG.get(t)
    if pag and os.path.exists(os.path.join(TXT, pag + '.txt')):
        for l in open(os.path.join(TXT, pag + '.txt'), encoding='utf-8'):
            if RE.search(l):
                print('   |', pag, l.rstrip()[:150])
