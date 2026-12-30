"""Revisão IDN1/CAM1 (30/12/2026): exemplos de ordem fora da D-263 nas temporadas em fases: entre os eliminados na mesma fase
(observação "<fase>, grupo x, nº"), a ordem do pacote segue a posição no grupo; a D-263 pede pontos (por jogo, se os grupos
têm tamanhos diferentes) e depois o critério oficial. Usa os pontos da tabela da fase (tabelas_publicadas.csv).
Uso: python -I revisao/IDN1/ordem.py <pasta do pacote>"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
tab = {}
tam = defaultdict(int)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    tab[(r['temporada'], r['fase'].lower(), r['grupo'].lower(), r['clube'])] = r
    tam[(r['temporada'], r['fase'].lower(), r['grupo'].lower())] += 1
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')): cf[r['temporada']].append(r)
for t, l in cf.items():
    grupos = defaultdict(list)
    for r in l:
        m = re.match(r'(.+?), grupo (\S+), (\d+)º', r['observacao'])
        if m: grupos[m.group(1)].append((int(r['posicao']), r['clube'], m.group(2)))
    for fase, v in grupos.items():
        lin = []
        for pos, c, g in v:
            x = tab.get((t, fase, 'grupo ' + g, c))
            if not x or not x['pontos'] or not x['jogos']: continue
            pts, j = int(x['pontos']), int(x['jogos'])
            lin.append((pos, c, g, pts, j, pts / j, tam[(t, fase, 'grupo ' + g)]))
        if len(lin) < 2: continue
        tams = {x[6] for x in lin}
        chave = (lambda x: -x[5]) if len(tams) > 1 else (lambda x: -x[3])
        ok = sorted(lin, key=lambda x: (chave(x),))
        ruins = [(a, b) for a, b in zip(sorted(lin), sorted(lin)[1:]) if chave(a) > chave(b)]
        if ruins:
            print(t, fase, 'tamanhos', sorted(tams), '| ex.:', '; '.join(f'{a[0]}º {a[1]} ({a[3]} pts/{a[4]}j) antes de {b[0]}º {b[1]} ({b[3]} pts/{b[4]}j)' for a, b in ruins[:2]))
