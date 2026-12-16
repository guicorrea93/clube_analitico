"""Revisão SWE1: rebaixados do pacote x "Nedflyttade" do infobox da Wikipédia sv (nos dois sentidos) e clubes que saem da
liga sem marca. Uso (raiz): python -I revisao/SWE1/rebaixados.py"""
import csv, io, json, os, re, sys, unicodedata
from collections import defaultdict
import pandas as pd
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/SWE1/'
P = 'data/coleta/swe-1/pacote/'
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
eds = [e for e in ler('edicoes.csv') if e['nome_oficial'] != 'Svenska Mästerskapet']
cf = defaultdict(list)
for r in ler('classificacao_final.csv'):
    cf[r['temporada']].append(r)
norm = lambda s: re.sub(r'[^a-z0-9]', '', ''.join(c for c in unicodedata.normalize('NFKD', s.lower()) if not unicodedata.combining(c)))
EXTRA = {'GAIS': 'gais', 'Helsingborgs IF': 'halsingborgsif', 'Jönköpings Södra IF': 'jonkopingssodra', 'BK Häcken': 'hacken',
         'IFK Holmsund': 'holmsund', 'Ludvika FfI': 'ludvika'}
tot = n = 0
for i, e in enumerate(eds):
    t = e['temporada']
    tt = f'{t[:4]}-{int(t[:4]) + 1}' if '/' in t else t
    f = f'{C}svwiki_page_{tt}.html'
    h = open(f, encoding='utf-8').read() if os.path.exists(f) else json.load(open(f'{C}svwiki_html_{tt}.json', encoding='utf-8'))['parse']['text']['*']
    h = re.sub(r'(colspan|rowspan)="(\d+)[^"]*"', r'\1="\2"', h)
    ned = None
    for x in pd.read_html(io.StringIO(h))[:2]:
        if x.shape[1] == 2:
            for _, r in x.iterrows():
                if str(r.iloc[0]).lower().startswith('nedflyttade'):
                    ned = str(r.iloc[1])
    pk = cf[t]
    reb = {r['clube'] for r in pk if r['situacao'] == 'rebaixado'}
    txt = norm(ned or '')
    sv = {r['clube'] for r in pk if norm(r['clube']) in txt or EXTRA.get(r['clube'], '#') in txt}
    prox = {r['clube'] for r in cf[eds[i + 1]['temporada']]} if i + 1 < len(eds) else None
    sai = {r['clube'] for r in pk} - prox if prox is not None else set()
    tot += len(reb)
    if reb != sv or (sai - reb):
        print(f"{t}\tpacote {sorted(reb)} | sv: {ned} | saem da liga sem marca: {sorted(sai - reb)} | obs: " +
              '; '.join(f"{r['clube']}: {r['observacao'][:90]}" for r in pk if r['clube'] in (sai - reb) | (reb ^ sv)))
    else:
        n += len(reb)
print(f'rebaixados no pacote: {tot}; iguais ao Nedflyttade da sv: {n}', file=sys.stderr)
