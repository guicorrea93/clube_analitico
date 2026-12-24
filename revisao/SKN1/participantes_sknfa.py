"""Revisão SKN1 (24/12/2026): clubes de cada temporada da Premier League no site da SKNFA (API, league 19) x clubes de
cada edição do pacote da skn-1: confere participantes, e com isso rebaixados e acessos de 2015/16 a 2025/26. Só leitura.
Uso (raiz): python -I revisao/SKN1/participantes_sknfa.py"""
import csv, glob, json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
sys.argv = ['x']
exec(open('revisao/SKN1/comparar_sknfa.py', encoding='utf-8').read().split("norm = lambda")[0].split('V = ')[0])
TIME = {}; TEMP = {}
src = open('revisao/SKN1/comparar_sknfa.py', encoding='utf-8').read()
exec(src[src.index('TIME = {'):src.index('LIGA = {')])
ev = []
for f in glob.glob('data/cache/revisao/SKN1/sknfa_ev_19_p*.json'):
    ev += json.load(open(f, encoding='utf-8'))
S = defaultdict(set)
for e in ev:
    t = TEMP.get((e['seasons'] or [0])[0])
    if t:
        for x in set(e['teams']):
            S[t].add(TIME.get(x, f'?{x}'))
P = defaultdict(set); REB = defaultdict(set)
for r in csv.DictReader(open('data/coleta/skn-1/pacote/classificacao_final.csv', encoding='utf-8')):
    c = 'SPD/Saddlers' if r['clube'] in ('SPD United', 'Saddlers United') else r['clube']
    P[r['temporada']].add(c)
    if r['situacao'] == 'rebaixado': REB[r['temporada']].add(c)
for t in sorted(S):
    print(f"{t}: SKNFA {len(S[t])} clubes, pacote {len(P[t])} | só SKNFA: {sorted(S[t]-P[t])} | só pacote: {sorted(P[t]-S[t])} | rebaixados no pacote: {sorted(REB[t])}")
