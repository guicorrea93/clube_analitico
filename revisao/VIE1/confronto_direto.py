"""Revisão VIE1 (30/12/2026): para os clubes empatados em pontos na classificação final do pacote (extraído do commit), calcula
o confronto direto (pontos, saldo, gols) pelos jogos do pacote. Só leitura.
Uso (raiz): python -I revisao/VIE1/confronto_direto.py <pasta do pacote> <temporada> [<temporada> ...]"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
J = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
C = list(csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')))
for T in sys.argv[2:]:
    cf = [r for r in C if r['temporada'] == T]
    g = defaultdict(list)
    for r in cf: g[r['pontos']].append(r['clube'])
    for pts, cl in g.items():
        if len(cl) < 2: continue
        s = {c: [0, 0, 0] for c in cl}
        for j in J:
            if j['temporada'] == T and j['mandante'] in s and j['visitante'] in s and j['gols_mandante'] != '':
                a, b, x, y = j['mandante'], j['visitante'], int(j['gols_mandante']), int(j['gols_visitante'])
                s[a][0] += 3 if x > y else 1 if x == y else 0; s[b][0] += 3 if y > x else 1 if x == y else 0
                s[a][1] += x - y; s[b][1] += y - x; s[a][2] += x; s[b][2] += y
        pos = {r['clube']: r['posicao'] for r in cf}
        print(T, pts, 'pts |', '; '.join(f"{pos[c]}º {c}: cd {s[c][0]} pts, saldo {s[c][1]}, gols {s[c][2]}" for c in cl))
