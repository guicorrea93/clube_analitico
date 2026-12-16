"""Revisão THA1: baixa as páginas de resultados do Soccerway (feed embutido, formato Flashscore) da liga tailandesa,
2000 a 2025-2026 (rótulos da página de arquivo). Cache em data/cache/revisao/THA1/sw_<rotulo>.html.
Uso (raiz): python -I revisao/THA1/baixar_sw.py"""
import sys
sys.path.insert(0, 'revisao/THA1')
from baixar import pegar

rots = ['2000', '2001-2002', '2002-2003', '2003-2004', '2004-2005'] + [str(a) for a in range(2006, 2021)] + \
       [f'{a}-{a+1}' for a in range(2021, 2026)]
for r in rots:
    d = pegar(f'https://int.soccerway.com/thailand/thai-league-1-{r}/results/', f'sw_{r}.html')
    n = d.decode('utf-8', 'replace').count('~AA÷') if d else None
    print(r, len(d) if d else None, n, flush=True)
