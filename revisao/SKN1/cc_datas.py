"""Revisão SKN1/BER1/BRB1 (24/12/2026): data de cada jogo do pacote x o último cabeçalho de data da página acima da linha do
jogo (fonte_id rsssf:<página>:<linha>). Mostra: cabeçalhos com '?', intervalo, só mês ou texto, e onde a data do pacote não
é a do cabeçalho; e datas fora de ordem dentro da mesma fase. Só leitura. Uso (raiz): python -I revisao/SKN1/cc_datas.py <slug>"""
import csv, re, sys
from collections import Counter, defaultdict
S = sys.argv[1]
sys.argv = ['x', S]
exec(open('revisao/SKN1/cc_notas.py', encoding='utf-8').read().split('AUT = ')[0])
MES = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
CAB = re.compile(r'\[([^\]]*)\]|\(([A-Z][a-z]{2}[^)]*)\)')
TIPO = Counter(); ex = defaultdict(list); n = 0
ultimo = {}
for j in csv.DictReader(open(f'data/coleta/{S}/pacote/partidas.csv', encoding='utf-8')):
    m = re.fullmatch(r'rsssf:([^:]+):(\d+)', j['fonte_id'])
    if not m:
        continue
    L = linhas(m.group(1)); i = int(m.group(2))
    cab = None
    for k in range(i, max(0, i - 40), -1):
        l = L[k]
        if k < i and re.match(r'^\s*\S.*\s\d+\s*-\s*\d+\s', l) and not re.search(r'[A-Z][a-z]{2} \d', l):
            continue
        mm = re.search(r'(?:^|\s)\[((?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[^\]]*)\]', l, re.I) or \
            re.search(r'\(((?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]* [^)]*)\)', l, re.I)
        if mm and (k < i or re.match(r'^\s*(Round|Matchday|Week|First|Second|Third|Final|Semi|\[)', l, re.I) or k == i):
            cab = mm.group(1); break
    n += 1
    if not cab:
        TIPO['sem cabeçalho'] += 1
        if j['data']:
            ex['data sem cabeçalho de data achado'].append((j['temporada'], j['data'], j['mandante'], j['visitante'], j['fonte_id']))
        continue
    c = cab.lower()
    if '?' in c: t = 'com ?'
    elif re.search(r'\d+\s*[-,&/]\s*\d+|\d+\s*-\s*[a-z]{3}', c): t = 'intervalo'
    elif not re.search(r'\d', c): t = 'só mês/texto'
    else: t = 'dia'
    TIPO[t] += 1
    md = re.match(r'([a-z]{3})[a-z]*\.? (\d+)', c)
    if t == 'dia' and md and md.group(1) in MES:
        mes, dia = MES[md.group(1)], int(md.group(2))
        if not j['data']:
            ex['dia no cabeçalho e pacote sem data'].append((j['temporada'], cab, j['mandante'], j['visitante'], j['fonte_id']))
        elif (int(j['data'][5:7]), int(j['data'][8:10])) != (mes, dia):
            ex['data diferente do cabeçalho'].append((j['temporada'], j['data'], cab, j['mandante'], j['visitante'], j['fonte_id']))
    elif t in ('com ?', 'intervalo', 'só mês/texto'):
        ex[f'{t}: pacote com data' if j['data'] else f'{t}: pacote sem data'].append((j['temporada'], j['data'], cab, j['mandante'], j['visitante'], j['observacao'][-60:]))
print('jogos', n, dict(TIPO))
for k, v in ex.items():
    print(f'== {k}: {len(v)}')
    for x in v[:25]:
        print('  ', x)
