"""Revisão BER1 (24/12/2026): para cada par de temporadas seguidas com classificação no pacote da ber-1, quem saiu (marcado
rebaixado ou não) e quem entrou; e as linhas da página da RSSSF com "relegat"/"promot"/"demot"/"withdr"/"expell". Só leitura.
Uso (raiz): python -I revisao/BER1/sobe_desce.py"""
import csv, html, re, sys, os
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/ber-1/pacote/'
cl = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cl[r['temporada']][r['clube']] = r
temps = sorted(cl)
def pag(t):
    a = int(t[:4]) + 1
    return f'berm{a % 100:02d}' if a < 2010 else f'berm{a}'
for i, t in enumerate(temps):
    n = len(cl[t])
    if n <= 2:
        continue
    reb = [c for c, r in cl[t].items() if r['situacao'] == 'rebaixado']
    prox = next((u for u in temps[i + 1:] if len(cl[u]) > 2), None)
    print(f'== {t} ({n} clubes) rebaixados no pacote: {reb}')
    if prox and int(prox[:4]) == int(t[:4]) + 1:
        sai = sorted(set(cl[t]) - set(cl[prox])); entra = sorted(set(cl[prox]) - set(cl[t]))
        print(f'   -> {prox}: saem {sai} | entram {entra}')
        for c in reb:
            if c in cl[prox]:
                print(f'   !! rebaixado {c} joga {prox}')
        for c in sai:
            if c not in reb:
                print(f'   ?? {c} sai sem a marca')
    f = f'data/coleta/ber-1/rsssf/{pag(t)}.html'
    if os.path.exists(f):
        tx = html.unescape(re.sub(r'<[^>]+>', '', open(f, encoding='latin-1').read())).split('\n')
        for k, l in enumerate(tx, 1):
            if re.search(r'relegat|promot|demot|withdr|expel|disqual|readmit|repriev|excluded|folded', l, re.I):
                print(f'   {pag(t)}:{k}: {l.strip()[:150]}')
