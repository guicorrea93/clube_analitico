# -*- coding: utf-8 -*-
"""IT1: acha linhas da lista (sem parte_de, coleta falta) cujos anos cruzam os de uma parte com slug (já no pacote)
do mesmo nome-base (nome sem o parêntese final) e do mesmo país. Uso: python sobreposicao.py <competicoes.csv>"""
import csv, sys, re, collections
def ano(x, d):
    try: return int(x)
    except ValueError: return d
n = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter=';'))
base = lambda s: re.sub(r'\s*\([^)]*\)\s*$', '', s).strip().lower()
g = collections.defaultdict(list)
for r in n: g[(r['pais'], base(r['nome']))].append(r)
for k, rs in g.items():
    partes = [r for r in rs if r['parte_de'] and r['slug']]
    lista = [r for r in rs if not r['parte_de'] and not r['slug']]
    for p in partes:
        for l in lista:
            a1, b1 = ano(p['inicio'], 0), ano(p['fim'], 2026)
            a2, b2 = ano(l['inicio'], 0), ano(l['fim'], 2026) if l['fim'] != 'atual' else 2026
            if a1 <= b2 and a2 <= b1:
                print('%s | parte %s %s-%s (%s) x lista %s %s-%s' % (k[0], p['id'], p['inicio'], p['fim'], p['slug'], l['id'], l['inicio'], l['fim']))
