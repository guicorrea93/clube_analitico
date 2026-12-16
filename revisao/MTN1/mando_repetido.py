"""Revisão MTN1: pares com o mesmo mando duas vezes na mesma fase (fora 'abd' e 'n/p') x ogol (cache da coleta, só
leitura) x Soccerway (cache da revisão). Uso (raiz): python -I revisao/MTN1/mando_repetido.py"""
import csv, sys, json, glob, os
from collections import defaultdict
sys.path.insert(0, 'revisao/MTN1')
sys.stdout.reconfigure(encoding='utf-8')
from sw_ler import jogos
from sw_x_pacote import NOME, POR_TEMP, TEMP
P = 'data/coleta/mtn-1/pacote/partidas.csv'
js = [j for j in csv.DictReader(open(P, encoding='utf-8')) if j['resultado_especial'] not in ('abd', 'n/p')]
g = defaultdict(list)
for j in js:
    g[(j['temporada'], j['fase'], j['mandante'], j['visitante'])].append(j)
og = {}
for j in js:
    for f in j['fonte_id'].split():
        if f.startswith('ogol:'):
            og[f[5:]] = j
ogol = {}
for f in glob.glob('data/coleta/mtn-1/ogol/*.json'):
    try:
        d = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    if isinstance(d, list):
        for x in d:
            if isinstance(x, dict) and 'id' in x:
                ogol[x['id']] = x
sw = defaultdict(list)
for f in glob.glob('data/cache/revisao/MTN1/sw_*.html'):
    rot = os.path.basename(f)[3:-5]
    t = TEMP.get(rot)
    if not t:
        continue
    for x in jogos(f):
        m = POR_TEMP.get((x['m'], t), NOME.get(x['m'], x['m'])); v = POR_TEMP.get((x['v'], t), NOME.get(x['v'], x['v']))
        sw[(t, frozenset((m, v)))].append((x['data'], m, x['g'], v))
for (t, fa, m, v), l in sorted(g.items()):
    if len(l) < 2:
        continue
    print(f'== {t} {fa}: {m} x {v} ({len(l)}x)')
    for j in l:
        o = [ogol.get(f[5:]) for f in j['fonte_id'].split() if f.startswith('ogol:')]
        o = o[0] if o else None
        print(f"   pacote {j['data']} r{j['rodada']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} [{j['fonte_id']}]"
              + (f" | ogol {o['data']} {o['mandante']} {o['resultado']} {o['visitante']}" if o else ''))
    for x in sorted(sw.get((t, frozenset((m, v))), [])):
        print(f'   soccerway {x}')
