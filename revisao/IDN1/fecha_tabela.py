"""Revisão IDN1/CAM1 (30/12/2026): tabela calculada dos jogos do pacote x tabelas_publicadas.csv, por temporada/fase/grupo
(só onde a fase tem jogos). Uso: python -I revisao/IDN1/fecha_tabela.py <pasta do pacote>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
calc = defaultdict(lambda: [0] * 6)
fases_com_jogo = set()
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['gols_mandante'] == '': continue
    gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
    k = (j['temporada'], j['fase'], j['grupo']); fases_com_jogo.add(k)
    for c, a, b in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
        r = calc[k + (c,)]; r[0] += 1; r[1] += a > b; r[2] += a == b; r[3] += a < b; r[4] += a; r[5] += b
n = d = 0
for t in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    k = (t['temporada'], t['fase'], t['grupo'])
    if k not in fases_com_jogo: continue
    pub = [int(t[x]) if t[x] != '' else None for x in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
    c = calc.get(k + (t['clube'],), [0] * 6)
    n += 1
    if pub != c: d += 1; print(*k, t['clube'], 'tabela', pub, 'jogos', c)
print('linhas', n, 'diferentes', d)
