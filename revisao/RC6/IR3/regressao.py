"""Regressão CAF e AFC: linhas que sumiram, apareceram ou mudaram entre fc675a484 e e7eb66540."""
import sys, os, csv, re; sys.path.insert(0, os.path.dirname(__file__)); import inv
n = inv.comp(inv.NOVO); b = inv.comp(inv.BASE)
on = {r['id']: r['conf'] for r in inv.ordem(inv.NOVO)}; ob = {r['id']: r['conf'] for r in inv.ordem(inv.BASE)}
pc = {}
for r in inv.ordem(inv.BASE) + inv.ordem(inv.NOVO): pc[r['pais']] = r['conf']
def conf(r): return on.get(r['id']) or ob.get(r['id']) or pc.get(r['pais']) or (r['pais'] if r['pais'] in ('CAF','AFC') else '?')
confs = set(sys.argv[1:] or ['CAF', 'AFC'])
N = {r['id']: r for r in n}; B = {r['id']: r for r in b}
ach = set()
for f in ['revisao/RC6/brutos/achados_INVF.csv', 'revisao/RC6/brutos/achados_INVA.csv', 'revisao/RC6/brutos/achados_INVR.csv']:
    for r in csv.DictReader(open(os.path.join(inv.REPO, f), encoding='utf-8')): ach.add(r['competicao'])
campos = ['pais','escopo','uf','nome','divisao','tipo','inicio','fim','situacao','slug','parte_de']
sumiu = [i for i in B if i not in N and conf(B[i]) in confs]
novo = [i for i in N if i not in B and conf(N[i]) in confs]
print('SUMIRAM', len(sumiu));
for i in sumiu: print('  -', i, '|', B[i]['nome'], B[i]['inicio'], B[i]['fim'], 'parte_de=' + B[i]['parte_de'], '| achado' if i in ach else '')
print('NOVAS', len(novo))
for i in novo: print('  +', i, '|', N[i]['nome'], N[i]['inicio'], N[i]['fim'], 'parte_de=' + N[i]['parte_de'], 'slug=' + N[i]['slug'])
from collections import Counter
mud = Counter(); semrazao = []
for i in N:
    if i in B and conf(N[i]) in confs:
        d = [k for k in campos if N[i][k] != B[i][k]]
        if d:
            for k in d: mud[k] += 1
            obs = N[i]['observacao']
            razao = i in ach or '30/12/2026' in obs or re.search(r'D-2[78]\d', obs)
            if not razao: semrazao.append((i, [(k, B[i][k], N[i][k]) for k in d]))
print('MUDANCAS por campo', dict(mud))
print('MUDARAM SEM ID NEM NOTA', len(semrazao))
for x in semrazao: print('  ~', x)
