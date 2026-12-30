"""Para cada id da entrada: linha na base, linha no e7eb66540, partes novas ligadas e a linha da ordem."""
import sys, csv; sys.path.insert(0, __import__('os').path.dirname(__file__)); import inv
n = inv.comp(inv.NOVO); b = inv.comp(inv.BASE); o = inv.ordem(inv.NOVO)
N = {r['id']: r for r in n}; B = {r['id']: r for r in b}; O = {r['id']: r for r in o}
C = ['pais','escopo','nome','divisao','tipo','inicio','fim','situacao','slug','parte_de','relacao']
for cid in sys.argv[1:]:
    print('=' * 20, cid)
    if cid in B: print('BASE:', inv.fmt(B[cid], C))
    else: print('BASE: (não existe)')
    if cid in N: print('NOVO:', inv.fmt(N[cid], C)); print('   obs:', N[cid]['observacao'][:900])
    else: print('NOVO: (não existe)')
    if cid in O: print('ORDEM:', inv.fmt(O[cid], ['conf','pos_conf','camada','marca','inicio','fim','situacao','coleta','slug']))
    for r in n:
        if r['parte_de'] and (r['id'].startswith(cid) or (cid in N and r['nome'].split(' (')[0].lower() in N[cid]['nome'].lower())) and r['id'] != cid:
            print('  PARTE:', inv.fmt(r, ['id'] + C), '| novo' if r['id'] not in B else '| já existia')
