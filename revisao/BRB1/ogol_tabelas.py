"""Revisão BRB1 (24/12/2026): tabela de cada edição de pontos corridos calculada só com os jogos do ogol (cache da coleta,
data/cache/ogol-brb-1/) e comparada com o 1º, o 2º e os dois últimos do pacote (classificacao_final.csv). 3 pontos por vitória.
Só leitura. Uso (raiz): python -I revisao/BRB1/ogol_tabelas.py"""
import csv, json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/brb-1/pacote/'
mapa = {'Haggart Hall FC': 'Haggatt Hall', 'Tudor Bridge FC': 'Tudor Bridge'}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
eds = {str(e['id']): e['nome'] for e in json.load(open('data/cache/ogol-brb-1/edicoes.json', encoding='utf-8'))}
for oid, t in sorted(eds.items(), key=lambda x: x[1]):
    try:
        og = json.load(open(f'data/cache/ogol-brb-1/{oid}.json', encoding='utf-8'))
    except FileNotFoundError:
        continue
    if not og or t in ('2018', '2019', '2020'):
        continue
    tab = defaultdict(lambda: [0, 0, 0, 0])  # pts, saldo, gp, jogos
    for o in og:
        if o['gols_mandante'] is None or str(o['fase']).startswith(('POff', '3/4', 'F')):
            continue
        m, v, a, b = mapa[o['mandante']], mapa[o['visitante']], o['gols_mandante'], o['gols_visitante']
        for c, gp, gc in ((m, a, b), (v, b, a)):
            x = tab[c]; x[0] += 3 if gp > gc else 1 if gp == gc else 0; x[1] += gp - gc; x[2] += gp; x[3] += 1
    ordem = sorted(tab, key=lambda c: (-tab[c][0], -tab[c][1], -tab[c][2]))
    pac = [r['clube'] for r in sorted(cf[t], key=lambda r: int(r['posicao']))]
    ok = 'OK' if ordem[:2] == pac[:2] else 'DIFERENTE'
    print(t, ok, '| ogol 1º-2º:', ordem[:2], [tab[c][0] for c in ordem[:2]], '| pacote:', pac[:2], '| ogol últimos:', ordem[-2:], '| pacote últimos:', pac[-2:])
