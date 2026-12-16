"""Revisão SWE1: matriz de resultados ("Resultattabell", Hemma \ Borta) da Wikipédia sv x jogos da liga do pacote, todas
as temporadas com matriz. Uso (raiz): python -I revisao/SWE1/comparar_matriz_sv.py > revisao/SWE1/comparar_matriz_sv.txt"""
import csv, io, json, os, re, sys
from collections import defaultdict, Counter
import pandas as pd
sys.path.insert(0, 'revisao/SWE1')
sys.stdout.reconfigure(encoding='utf-8')
from comparar_svwiki_nomes import clube
C = 'data/cache/revisao/SWE1/'
eds = [e for e in csv.DictReader(open('data/coleta/swe-1/pacote/edicoes.csv', encoding='utf-8')) if e['nome_oficial'] != 'Svenska Mästerskapet']
pk = defaultdict(lambda: defaultdict(list))
for j in csv.DictReader(open('data/coleta/swe-1/pacote/partidas.csv', encoding='utf-8')):
    if j['fase'] in ('Liga', 'Fase regular'):
        pk[j['temporada']][(j['mandante'], j['visitante'])].append(j)
tot = Counter(); dec = defaultdict(Counter)
for e in eds:
    t = e['temporada']
    tt = f'{t[:4]}-{int(t[:4]) + 1}' if '/' in t else t
    f = f'{C}svwiki_page_{tt}.html'
    h = open(f, encoding='utf-8').read() if os.path.exists(f) else json.load(open(f'{C}svwiki_html_{tt}.json', encoding='utf-8'))['parse']['text']['*']
    h = re.sub(r'(colspan|rowspan)="(\d+)[^"]*"', r'\1="\2"', h)
    ms = [x for x in pd.read_html(io.StringIO(h)) if x.shape[0] >= 9 and x.shape[1] == x.shape[0] and 'Hemma' in str(x.iloc[0, 0])]
    if not ms:
        tot['sem matriz'] += 1; print(f'{t}\tSEM MATRIZ'); continue
    m = ms[0]
    times = [clube(str(m.iloc[i, 0])) for i in range(1, m.shape[0])]
    d = (int(t[:4]) // 10) * 10
    for i, a in enumerate(times, 1):
        for k, b in enumerate(times, 1):
            if i == k:
                continue
            cel = str(m.iloc[i, k])
            res = re.findall(r'(\d+)\s*[–-]\s*(\d+)', cel)
            if not res:
                continue
            js = pk[t].get((a, b), [])
            pres = sorted((int(j['gols_mandante']), int(j['gols_visitante'])) for j in js if j['gols_mandante'] != '')
            svr = sorted((int(x), int(y)) for x, y in res)
            tot['células'] += 1; dec[d]['células'] += 1
            if not js:
                tot['sem jogo no pacote'] += 1; print(f'{t}\tSEM JOGO\t{a} x {b} sv {cel}'); continue
            if pres == svr:
                tot['iguais'] += 1; dec[d]['iguais'] += 1
            else:
                inv = sorted((y, x) for x, y in pres) == sorted((int(y), int(x)) for x, y in res) and False
                rev = sorted((int(j['gols_visitante']), int(j['gols_mandante'])) for j in pk[t].get((b, a), []) if j['gols_mandante'] != '')
                tag = 'MANDO?' if rev == svr else 'PLACAR'
                tot[tag] += 1; dec[d]['diferentes'] += 1
                print(f'{t}\t{tag}\t{a} x {b}: sv {cel} | pacote {pres} ({"; ".join(j["fonte"] + " " + (j["data"] or "") for j in js)})')
print(tot, file=sys.stderr)
for x in sorted(dec):
    print(x, dict(dec[x]), file=sys.stderr)
