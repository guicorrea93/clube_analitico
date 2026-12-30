# -*- coding: utf-8 -*-
"""IT1 (2ª reconferência do inventário, 30/12/2026): compara competicoes.csv e ordem-de-importancia.csv
entre dois commits (lidos de arquivos extraídos com git show) e lista o que entrou, saiu e mudou.
Uso: python diff_inventario.py <comp_base.csv> <comp_novo.csv> <ordem_base.csv> <ordem_novo.csv>
Só leitura."""
import csv, sys, collections

def ler(p):
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter=';'))

cb, cn, ob, on = (ler(p) for p in sys.argv[1:5])
B = {r['id']: r for r in cb}
N = {r['id']: r for r in cn}
print('base: %d linhas (%d partes) | novo: %d linhas (%d partes)' % (
    len(cb), sum(1 for r in cb if r['parte_de']), len(cn), sum(1 for r in cn if r['parte_de'])))
dup = [k for k, v in collections.Counter(r['id'] for r in cn).items() if v > 1]
print('ids repetidos no novo:', dup)
print('\n== SAÍRAM ==')
for k in B:
    if k not in N:
        r = B[k]; print(' -', k, '|', r['nome'], r['inicio'], r['fim'], 'parte_de=' + r['parte_de'], 'slug=' + r['slug'])
print('\n== ENTRARAM ==')
for k in N:
    if k not in B:
        r = N[k]; print(' +', k, '|', r['nome'], r['inicio'], r['fim'], 'div=' + r['divisao'], 'tipo=' + r['tipo'],
                        'parte_de=' + r['parte_de'], 'slug=' + r['slug'])
print('\n== MUDARAM (campos fora observacao/relacao) ==')
campos = ['pais', 'escopo', 'uf', 'nome', 'divisao', 'tipo', 'inicio', 'fim', 'situacao', 'fonte', 'slug', 'parte_de']
cont = collections.Counter()
so_texto = []
for k in N:
    if k in B:
        d = [(c, B[k][c], N[k][c]) for c in campos if B[k][c] != N[k][c]]
        if d:
            for c, _, _ in d: cont[c] += 1
            if not (len(d) == 1 and d[0][0] == 'divisao' and (k.startswith('par-') or k.startswith('arg-'))):
                print(' ~', k, '|', '; '.join('%s: %r -> %r' % x for x in d))
        elif B[k]['observacao'] != N[k]['observacao'] or B[k]['relacao'] != N[k]['relacao']:
            so_texto.append(k)
print('contagem por campo:', dict(cont))
print('\n== só observação/relação mudou: %d ==' % len(so_texto))
pref = collections.Counter(k.split('-')[0] for k in so_texto)
print(dict(pref))
for k in so_texto:
    if not (k.startswith('par-') or k.startswith('arg-')):
        print(' .', k)
# ordem
print('\n== ORDEM ==')
OB = {r['id']: r for r in ob}; ON = {r['id']: r for r in on}
print('ordem base %d, novo %d' % (len(ob), len(on)))
lista_n = {r['id'] for r in cn if not r['parte_de']}
print('competições sem parte_de no novo: %d; no ordem: %d; diferença:' % (len(lista_n), len(ON)),
      sorted(lista_n ^ set(ON))[:20])
for k in ON:
    if k not in OB: print(' + ordem', k, ON[k]['camada'], ON[k]['coleta'], ON[k]['marca'], ON[k]['inicio'], ON[k]['fim'])
for k in OB:
    if k not in ON: print(' - ordem', k, OB[k]['camada'], OB[k]['coleta'])
# coerência das partes
print('\n== PARTES: pai inexistente / pai que é parte ==')
for r in cn:
    if r['parte_de']:
        if r['parte_de'] not in N: print(' ! pai inexistente', r['id'], r['parte_de'])
        elif N[r['parte_de']]['parte_de']: print(' ! pai é parte', r['id'], r['parte_de'])
