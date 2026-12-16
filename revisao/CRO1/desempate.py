"""Revisão CRO1: em cada empate de pontos da tabela oficial (hnl.hr), qual critério reproduz a ordem oficial:
confronto direto (pontos, saldo, gols fora no confronto) ou saldo de gols geral. Jogos do pacote.
Uso (raiz): python -I revisao/CRO1/desempate.py > revisao/CRO1/desempate.txt"""
import csv, sys
from collections import defaultdict
from itertools import groupby
sys.path.insert(0, 'revisao/CRO1'); sys.stdout.reconfigure(encoding='utf-8')
import hnl
from comparar_hnl import nome_tab

js = defaultdict(list)
for j in csv.DictReader(open('data/coleta/cro-1/pacote/partidas.csv', encoding='utf-8')):
    js[j['temporada']].append(j)
res = defaultdict(int)
for t in hnl.TEMPS:
    pv = 2 if t <= '1993/94' else 3
    tabs = hnl.ler(t)['tabelas']
    fin = [(f, l) for f, l in tabs if 'PRVAKA' in f or 'OSTANAK' in f or 'ZA "A"' in f or 'ZAVR' in f] or [tabs[-1]]
    for f, l in fin:
        l = [dict(r, nome=nome_tab(t, r['clube'])) for r in l]
        for pts, g in groupby(l, key=lambda r: r['pts']):
            g = list(g)
            if len(g) < 2:
                continue
            cl = [r['nome'] for r in g]
            h = {c: [0, 0, 0, 0] for c in cl}  # pts, gp, gc, gols fora
            for j in js[t]:
                if j['mandante'] in h and j['visitante'] in h and j['gols_mandante'] != '':
                    a, b = int(j['gols_mandante']), int(j['gols_visitante'])
                    m, v = j['mandante'], j['visitante']
                    h[m][0] += pv if a > b else 1 if a == b else 0
                    h[v][0] += pv if b > a else 1 if a == b else 0
                    h[m][1] += a; h[m][2] += b; h[v][1] += b; h[v][2] += a; h[v][3] += b
            por_h2h = sorted(cl, key=lambda c: (-h[c][0], -(h[c][1] - h[c][2]), -h[c][3]))
            sal = {r['nome']: (r['gp'] - r['gc'], r['gp']) for r in g}
            por_saldo = sorted(cl, key=lambda c: (-sal[c][0], -sal[c][1]))
            ok_h = por_h2h == cl; ok_s = por_saldo == cl
            k = 'os dois' if ok_h and ok_s else 'só confronto' if ok_h else 'só saldo' if ok_s else 'nenhum'
            res[k] += 1
            if k != 'os dois':
                print(f"{t} {f or 'tabela'} {pts} pts: oficial {cl} | confronto {por_h2h} {[h[c] for c in cl]} | saldo {por_saldo} -> {k}")
print(dict(res))
