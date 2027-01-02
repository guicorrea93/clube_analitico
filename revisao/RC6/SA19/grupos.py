# Tabela de cada grupo de uma fase, calculada dos jogos (só leitura). Uso: grupos.py <commit> <slug> <temporada> <fase> [pv]
import csv, io, subprocess, sys
from collections import defaultdict
c, slug, temp, fase = sys.argv[1:5]; pv = int(sys.argv[5]) if len(sys.argv) > 5 else 3
js = [j for j in csv.DictReader(io.StringIO(subprocess.run(['git','show',f'{c}:data/coleta/{slug}/pacote/partidas.csv'],capture_output=True,check=True).stdout.decode('utf-8'))) if j['temporada']==temp and j['fase']==fase]
t = defaultdict(lambda: defaultdict(lambda: [0,0,0,0,0,0]))
for j in js:
    if j['resultado_especial'] in ('n/p','anulado','abd') or j['gols_mandante']=='' : continue
    gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
    for a, ga, gb in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
        x = t[j['grupo']][a]; x[0]+=1; x[4]+=ga; x[5]+=gb; x[1 if ga>gb else 2 if ga==gb else 3]+=1
for g in sorted(t):
    for k,(cl,x) in enumerate(sorted(t[g].items(), key=lambda kv: (-(kv[1][1]*pv+kv[1][2]), -(kv[1][4]-kv[1][5]), -kv[1][4])),1):
        print(f"{g:14} {k} {cl[:30]:30} {x[0]}J {x[1]}-{x[2]}-{x[3]} {x[4]}:{x[5]} {x[1]*pv+x[2]}p")
