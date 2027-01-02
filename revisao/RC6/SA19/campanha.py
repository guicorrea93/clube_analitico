# Campanha por fase de cada clube numa edição (só leitura, git show). Uso: campanha.py <commit> <slug> <temporada> [pv]
import csv, io, subprocess, sys
from collections import defaultdict
c, slug, temp = sys.argv[1:4]; pv = int(sys.argv[4]) if len(sys.argv) > 4 else 3
ler = lambda a: list(csv.DictReader(io.StringIO(subprocess.run(['git','show',f'{c}:data/coleta/{slug}/pacote/{a}.csv'],capture_output=True,check=True).stdout.decode('utf-8'))))
js = [j for j in ler('partidas') if j['temporada'] == temp]
t = defaultdict(lambda: defaultdict(lambda: [0,0,0,0,0,0]))  # J V E D GP GC
for j in js:
    if j['resultado_especial'] in ('n/p','anulado','abd'): continue
    m, v = j['mandante'], j['visitante']
    gm, gv = j['gols_mandante'], j['gols_visitante']
    if gm == '' or gv == '':
        re_ = j['resultado_especial']
        if re_ == 'wo_m': gm, gv = 1, 0
        elif re_ == 'wo_v': gm, gv = 0, 1
        else: continue
    gm, gv = int(gm), int(gv)
    f = j['fase'] + ('/' + j['grupo'] if j['grupo'] else '')
    for a, b, ga, gb in ((m, v, gm, gv), (v, m, gv, gm)):
        x = t[a][f]; x[0] += 1; x[4] += ga; x[5] += gb
        x[1 if ga > gb else 2 if ga == gb else 3] += 1
cl = [r for r in ler('classificacao_final') if r['temporada'] == temp]
for r in sorted(cl, key=lambda r: int(r['posicao'])):
    fs = t[r['clube']]
    s = '; '.join(f"{f}: {x[0]}J {x[1]*pv+x[2]}p {x[4]-x[5]:+d} {x[4]}gp" for f, x in fs.items())
    print(f"{r['posicao']:>3} {r['clube'][:32]:32} {r['jogos']}J {r['pontos']}p {r['situacao']:10} | {s}")
