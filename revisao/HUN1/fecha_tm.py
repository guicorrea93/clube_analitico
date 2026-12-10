"""Revisão HUN1: a tabela calculada dos jogos do transfermarkt e a dos jogos do pacote fecham com a classificação final?
Uso (raiz): python -I revisao/HUN1/fecha_tm.py"""
import csv, glob, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/HUN1'); sys.stdout.reconfigure(encoding='utf-8')
import tm
from comparar_tm import MAPA, pk
cf = defaultdict(dict)
for r in csv.DictReader(open('data/coleta/hun-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = [int(r[k]) for k in ('vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
def tab(js):
    t = defaultdict(lambda: [0] * 5)
    for m, v, a, b in js:
        for c, x, y in ((m, a, b), (v, b, a)):
            t[c][0 if x > y else 1 if x == y else 2] += 1; t[c][3] += x; t[c][4] += y
    return t
for f in sorted(glob.glob('data/cache/revisao/HUN1/tm_UNG1_*.html')):
    y = int(f[-9:-5]); t = f'{y}/{str(y + 1)[2:]}'
    if y > 1999 or t not in pk: continue
    js = [j for j in tm.ler(f) if j['gm'] is not None]
    if len(js) < 100: continue
    a = tab([(MAPA[j['m']], MAPA[j['v']], j['gm'], j['gv']) for j in js])
    b = tab([(r['mandante'], r['visitante'], int(r['gols_mandante']), int(r['gols_visitante'])) for r in pk[t] if r['gols_mandante']])
    ok_a = [c for c in cf[t] if a.get(c) == cf[t][c]]; ok_b = [c for c in cf[t] if b.get(c) == cf[t][c]]
    print(t, f'clubes {len(cf[t])}: fecham tm {len(ok_a)} | fecham jogos do pacote {len(ok_b)}', 'tm não fecha:', [c for c in cf[t] if c not in ok_a][:8])
