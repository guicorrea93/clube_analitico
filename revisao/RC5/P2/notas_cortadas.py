"""Notas das edições (EDS.nota) com parêntese aberto ou trecho cortado pela regra FONTE_NA_NOTA (nota_da_edicao)."""
import glob, re
from comum import *
n_desbal = 0; linhas = []
for f in sorted(glob.glob(os.path.join(RAIZ, 'painel', 'dados', '*.js'))):
    slug = os.path.basename(f)[:-3]
    for e in dados(slug)['EDS']:
        nt = e.get('nota') or ''
        if nt.count('(') != nt.count(')'):
            n_desbal += 1
            linhas.append(f"{slug}\t{e.get('id')}\t{nt[:300]}")
print('notas com parênteses desbalanceados:', n_desbal)
print('\n'.join(linhas))
