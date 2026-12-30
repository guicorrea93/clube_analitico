"""Revisão VIE1 (30/12/2026): tabela calculada dos jogos do pacote (extraído do commit) de uma temporada/fase/grupo, ao lado da
classificação final e da tabela publicada do pacote. Só leitura.
Uso (raiz): python -I revisao/VIE1/tabela_jogos.py <pasta do pacote> <temporada> [<fase> [<grupo>]]"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P, T = sys.argv[1].rstrip('/') + '/', sys.argv[2]
F = sys.argv[3] if len(sys.argv) > 3 else None
G = sys.argv[4] if len(sys.argv) > 4 else None
t = defaultdict(lambda: [0] * 6)
gols = n = 0
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['temporada'] != T or (F and j['fase'] != F) or (G and j['grupo'] != G) or j['gols_mandante'] == '':
        continue
    a, b, x, y = j['mandante'], j['visitante'], int(j['gols_mandante']), int(j['gols_visitante'])
    n += 1; gols += x + y
    for c, p, q in ((a, x, y), (b, y, x)):
        r = t[c]; r[0] += 1; r[1 + (0 if p > q else 1 if p == q else 2)] += 1; r[4] += p; r[5] += q
print(f'{T} {F or ""} {G or ""}: {n} jogos, {gols} gols')
cf = {r['clube']: r for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')) if r['temporada'] == T}
tp = {r['clube']: r for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')) if r['temporada'] == T and (not F or r['fase'] == F) and (not G or r['grupo'] == G)}
K = ['jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra']
for c in sorted(set(t) | set(tp), key=lambda c: int(cf[c]['posicao']) if c in cf else 99):
    a = t.get(c); f = cf.get(c); p = tp.get(c)
    fs = [int(f[k] or 0) for k in K] + [f['pontos'], f['ajuste_pontos'], f['situacao']] if f else None
    ps = [int(p[k] or 0) for k in K] + [p['pontos']] if p else None
    print(f"{(f or {}).get('posicao', '?'):>3} {c:35} jogos {a} | final {fs} | publicada {ps} {'' if not p or (a and ps[:6] == a) else '<<'}")
