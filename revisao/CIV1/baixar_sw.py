"""Revisão CIV1: baixa as páginas de resultados do Soccerway (feed embutido, formato Flashscore) da Ligue 1 marfinense.
Cache em data/cache/revisao/CIV1/sw_<rotulo>.html. Uso (raiz): python -I revisao/CIV1/baixar_sw.py"""
import sys
sys.path.insert(0, 'revisao/CIV1')
from baixar import pegar

rots = [str(a) for a in range(2005, 2013)] + [f'{a}-{a+1}' for a in range(2011, 2026)]
for r in rots:
    d = pegar(f'https://int.soccerway.com/ivory-coast/ligue-1-{r}/results/', f'sw_{r}.html')
    n = d.decode('utf-8', 'replace').count('~AA÷') if d else None
    print(r, len(d) if d else None, n, flush=True)
