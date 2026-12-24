"""Revisão SKN1 (24/12/2026): rebaixados e acessos da skn-1. Para cada edição com página: (1) os rebaixados marcados no
pacote; (2) as linhas da página com relegat/demot/promot/relegation (no trecho da edição e até 120 linhas depois); (3) quem
some da 1ª no ano seguinte sem marca e quem foi marcado e joga o ano seguinte. Só leitura.
Uso (raiz): python -I revisao/SKN1/rebaixados.py"""
import csv, re, sys
from collections import defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'coleta/comum-concacaf'); sys.path.insert(0, 'coleta/skn-1')
import edicoes, rsssf_concacaf as R
P = 'data/coleta/skn-1/pacote/'
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
jog = defaultdict(set)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    jog[j['temporada']] |= {j['mandante'], j['visitante']}
ts = [e.temporada for e in edicoes.EDICOES]
for i, e in enumerate(edicoes.EDICOES):
    if not e.trechos and not e.tabelas:
        continue
    rb = [r['clube'] for r in cf[e.temporada] if r['situacao'] == 'rebaixado']
    print(f'=== {e.temporada}  pacote rebaixados: {rb}')
    for pg, a, z in (e.trechos or e.tabelas):
        ls = R.texto(Path(f'data/coleta/skn-1/rsssf/{pg}.html'))
        z = z or len(ls)
        for k in range(a, min(len(ls), z + 120)):
            if re.search(r'relegat|demot|promot|play-?off.*(relegation|promotion)|bottom|drop', ls[k], re.I):
                print(f'   {pg}:{k}{"*" if k >= z else " "} {ls[k].strip()[:150]}')
    if i + 1 < len(ts):
        prox = ts[i + 1]
        clubs = {r['clube'] for r in cf[e.temporada]} | jog[e.temporada]
        prox_c = {r['clube'] for r in cf[prox]} | jog[prox]
        if prox_c and len(prox_c) > 2:
            sai = sorted(c for c in clubs - prox_c if c not in rb)
            volta = sorted(c for c in rb if c in prox_c)
            if sai: print(f'   some em {prox} sem marca: {sai}')
            if volta: print(f'   MARCADO e joga {prox}: {volta}')
