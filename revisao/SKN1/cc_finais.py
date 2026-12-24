"""Revisão SKN1 (24/12/2026): jogos da fase "Final" do pacote da skn-1, do ponto de vista do campeão, ao lado da linha da
lista de campeões da RSSSF (stkittschamp.html, que dá os placares da série final). Só leitura.
Uso (raiz): python -I revisao/SKN1/cc_finais.py"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
sys.argv = ['x', 'skn-1']
exec(open('revisao/SKN1/cc_notas.py', encoding='utf-8').read().split('AUT = ')[0])
L = texto('data/coleta/skn-1/rsssf/stkittschamp.html')
lista = {}
for l in L:
    m = re.match(r'^(\d{4}(?:/\d{2})?)\s+(.*)$', l)
    if m and m.group(1) not in lista:   # a lista de Névis vem depois, com os mesmos anos
        lista[m.group(1)] = re.sub(r'\s+', ' ', m.group(2))
F = defaultdict(list)
for j in csv.DictReader(open('data/coleta/skn-1/pacote/partidas.csv', encoding='utf-8')):
    if j['fase'] == 'Final':
        F[j['temporada']].append(j)
for e in csv.DictReader(open('data/coleta/skn-1/pacote/edicoes.csv', encoding='utf-8')):
    t = e['temporada']
    if not F[t]:
        continue
    c = e['campeao']
    s = []
    for j in F[t]:
        if j['resultado_especial'] in ('wo', 'awd') and j['gols_mandante'] == '':
            s.append(f"{j['resultado_especial']}({j['observacao'][:25]})"); continue
        gm, gv = j['gols_mandante'], j['gols_visitante']
        a, b = (gm, gv) if j['mandante'] == c else (gv, gm)
        p = ''
        if j['penaltis_mandante']:
            pa, pb = (j['penaltis_mandante'], j['penaltis_visitante']) if j['mandante'] == c else (j['penaltis_visitante'], j['penaltis_mandante'])
            p = f'(p{pa}-{pb})'
        s.append(f'{a}-{b}{p}')
    print(f"{t:8} pacote: {' '.join(s):30} | lista: {lista.get(t, '?')}")
