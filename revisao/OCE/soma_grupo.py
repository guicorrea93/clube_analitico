"""Soma os jogos do pacote de uma temporada/fase/grupo e compara com tabelas_publicadas. python -I revisao/OCE/soma_grupo.py slug temporada [fase] [grupo]"""
import csv, sys
from collections import defaultdict
slug, t = sys.argv[1], sys.argv[2]
fase = sys.argv[3] if len(sys.argv) > 3 else None
grupo = sys.argv[4] if len(sys.argv) > 4 else None
S = defaultdict(lambda: [0]*6)
for p in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    if p['temporada'] != t or (fase and p['fase'] != fase) or (grupo is not None and p['grupo'] != grupo): continue
    if p['gols_mandante'] == '' : continue
    gm, gv = int(p['gols_mandante']), int(p['gols_visitante'])
    for c, a, b in ((p['mandante'], gm, gv), (p['visitante'], gv, gm)):
        s = S[c]; s[0] += 1; s[1] += a > b; s[2] += a == b; s[3] += a < b; s[4] += a; s[5] += b
tab = {}
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    if r['temporada'] == t and (not fase or r['fase'] == fase) and (grupo is None or r['grupo'] == grupo):
        tab[r['clube']] = [int(r[k] or 0) for k in ('jogos','vitorias','empates','derrotas','gols_pro','gols_contra')]
for c in sorted(set(S) | set(tab)):
    a, b = S.get(c), tab.get(c)
    print(('OK ' if a == b else 'DIF'), c, 'jogos:', a, 'tabela:', b)
