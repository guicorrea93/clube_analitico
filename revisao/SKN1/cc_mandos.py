"""Revisão SKN1/BER1/BRB1 (24/12/2026): por edição, clubes com muito menos jogos como mandante do que como visitante (pista de
jogos perdidos na leitura, ex.: mandante terminado em "'s"); e linhas de jogo da página com mandante terminado em "'s" que não
viraram jogo no pacote. Só leitura. Uso (raiz): python -X utf8 -I revisao/SKN1/cc_mandos.py <slug>"""
import csv, glob, os, re, sys
from collections import Counter, defaultdict
S = sys.argv[1]
sys.argv = ['x', S]
exec(open('revisao/SKN1/cc_notas.py', encoding='utf-8').read().split('AUT = ')[0])
M = defaultdict(Counter); V = defaultdict(Counter); lidas = set()
for j in csv.DictReader(open(f'data/coleta/{S}/pacote/partidas.csv', encoding='utf-8')):
    if j['fase'] in ('Fase única', 'Primeira fase'):
        M[j['temporada']][j['mandante']] += 1; V[j['temporada']][j['visitante']] += 1
    m = re.fullmatch(r'rsssf:([^:]+):(\d+)', j['fonte_id'])
    if m:
        lidas.add((m.group(1), int(m.group(2))))
for t in M:
    for c in set(M[t]) | set(V[t]):
        if V[t][c] >= 4 and M[t][c] <= V[t][c] // 3:
            print('MANDOS', t, c, 'mandante', M[t][c], 'visitante', V[t][c])
JOGO = re.compile(r"^(\S.*?'s)\s+(\d+\s*-\s*\d+|awd|abd|bt|lt|drw|n/p|ppd)\s+\S")
n = Counter()
for f in sorted(glob.glob(f'data/coleta/{S}/rsssf/*.html')):
    p = os.path.basename(f)[:-5]
    for i, l in enumerate(texto(f)):
        if JOGO.match(l):
            n['linhas'] += 1
            if (p, i) not in lidas:
                n['fora'] += 1
                print('FORA', p, i, l.strip()[:70])
print(dict(n))
